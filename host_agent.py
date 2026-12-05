import socket
import struct
import sys
import time

import oqs
from Crypto.Cipher import AES


# X25519 is the classical O2 baseline.
try:
    from cryptography.hazmat.primitives.asymmetric.x25519 import (
        X25519PrivateKey,
        X25519PublicKey,
    )
    from cryptography.hazmat.primitives.serialization import (
        Encoding,
        PublicFormat,
    )

    _HAVE_X25519 = True
except ImportError:
    _HAVE_X25519 = False


# ─────────────────────────────────────────────
# CONFIGURATION
# ─────────────────────────────────────────────

KEM_PORT = 9000
MESSAGE_PORT = 9001
MAX_MESSAGE = 16 * 1024 * 1024

HEADER_FORMAT = "!I"
HEADER_SIZE = struct.calcsize(HEADER_FORMAT)

QUIT_MARKER = b"QUIT"

BASELINE_PING = b"ping"
BASELINE_PONG = b"pong"


# ─────────────────────────────────────────────
# FRAMED SOCKET I/O
# ─────────────────────────────────────────────

def send_framed(sock, data_bytes):
    """
    Send bytes prefixed with a 4-byte network-order length.

    sendall() guarantees that the complete frame is handed to the TCP stack.
    """
    if len(data_bytes) > MAX_MESSAGE:
        raise ValueError(
            f"Message of {len(data_bytes)} bytes is too large"
        )

    header = struct.pack(HEADER_FORMAT, len(data_bytes))
    sock.sendall(header + data_bytes)


def recv_exactly(sock, num_bytes):
    """
    Read exactly num_bytes from a TCP stream.

    Returns None if the peer closes before any bytes are received.
    """
    chunks = []
    received = 0

    while received < num_bytes:
        chunk = sock.recv(min(num_bytes - received, 65536))

        if not chunk:
            if received == 0:
                return None

            raise ConnectionError(
                f"Connection closed after {received} "
                f"of {num_bytes} bytes"
            )

        chunks.append(chunk)
        received += len(chunk)

    return b"".join(chunks)


def recv_framed(sock):
    """
    Receive one length-prefixed frame.
    """
    header = recv_exactly(sock, HEADER_SIZE)

    if header is None:
        return None

    (length,) = struct.unpack(HEADER_FORMAT, header)

    if length > MAX_MESSAGE:
        raise ValueError(
            f"Peer announced a {length} byte message; refusing"
        )

    body = recv_exactly(sock, length)

    if body is None:
        raise ConnectionError("Connection closed mid-message")

    return body


def disable_nagle(sock):
    """
    Disable Nagle's algorithm for latency measurements.
    """
    sock.setsockopt(
        socket.IPPROTO_TCP,
        socket.TCP_NODELAY,
        1,
    )


# ─────────────────────────────────────────────
# AES-256-GCM
# ─────────────────────────────────────────────

def aes_encrypt(key, plaintext):
    """
    Encrypt a string using AES-256-GCM.

    Output:
        nonce || tag || ciphertext
    """
    cipher = AES.new(key, AES.MODE_GCM)

    ciphertext, tag = cipher.encrypt_and_digest(
        plaintext.encode()
    )

    return cipher.nonce + tag + ciphertext


def aes_decrypt(key, package):
    """
    Decrypt a package produced by aes_encrypt().
    """
    nonce = package[:16]
    tag = package[16:32]
    ciphertext = package[32:]

    cipher = AES.new(
        key,
        AES.MODE_GCM,
        nonce=nonce,
    )

    return cipher.decrypt_and_verify(
        ciphertext,
        tag,
    ).decode()


# ─────────────────────────────────────────────
# X25519 WARM-UP
# ─────────────────────────────────────────────

def warmup_x25519():
    """
    Warm up the cryptography/OpenSSL X25519 backend.

    The benchmark launches a fresh Python process for every iteration.
    The first X25519 operation in a fresh process may pay one-time backend
    initialization costs.

    Performing a throwaway key-generation + serialization + parsing +
    exchange sequence before the timer starts prevents that initialization
    cost from being counted as X25519 handshake latency.

    This must run on BOTH the client and the server.
    """
    if not _HAVE_X25519:
        raise RuntimeError(
            "X25519 requested but the 'cryptography' "
            "package is not installed"
        )

    private_a = X25519PrivateKey.generate()
    private_b = X25519PrivateKey.generate()

    public_a_bytes = private_a.public_key().public_bytes(
        Encoding.Raw,
        PublicFormat.Raw,
    )

    public_b_bytes = private_b.public_key().public_bytes(
        Encoding.Raw,
        PublicFormat.Raw,
    )

    public_a = X25519PublicKey.from_public_bytes(
        public_a_bytes
    )

    public_b = X25519PublicKey.from_public_bytes(
        public_b_bytes
    )

    # Exercise the scalar multiplication path as well.
    private_a.exchange(public_b)
    private_b.exchange(public_a)


# ─────────────────────────────────────────────
# PQC KEM — SERVER
# ─────────────────────────────────────────────

def run_kem_server(listen_ip, alg):
    """
    KEM server.

    Receives the client's public key, encapsulates a shared secret,
    and returns the KEM ciphertext.
    """
    print(
        f"[KEM SERVER] Listening on {listen_ip}:{KEM_PORT} "
        f"| Algorithm: {alg}"
    )

    server = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM,
    )

    server.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1,
    )

    server.bind((listen_ip, KEM_PORT))
    server.listen(1)

    conn, addr = server.accept()
    disable_nagle(conn)

    # Server timing is retained for diagnostic purposes.
    t_start = time.perf_counter()

    public_key = recv_framed(conn)

    if public_key is None:
        raise ConnectionError(
            "Client disconnected before sending public key"
        )

    kem = oqs.KeyEncapsulation(alg)

    ciphertext, shared_secret = kem.encap_secret(
        public_key
    )

    send_framed(
        conn,
        ciphertext,
    )

    t_end = time.perf_counter()

    handshake_ms = (
        t_end - t_start
    ) * 1000

    conn.close()
    server.close()
    kem.free()

    aes_key = shared_secret[:32]

    print(
        f"[KEM SERVER] Handshake done in "
        f"{handshake_ms:.3f} ms"
    )

    print(
        f"[KEM SERVER] Public key {len(public_key)} bytes "
        f"| Ciphertext {len(ciphertext)} bytes"
    )

    return aes_key, handshake_ms


# ─────────────────────────────────────────────
# PQC KEM — CLIENT
# ─────────────────────────────────────────────

def run_kem_client(server_ip, alg):
    """
    KEM client.

    Timing includes:
        key generation
        TCP connection
        public-key transmission
        server encapsulation/network response
        decapsulation

    This is the initiator-side end-to-end handshake measurement.
    """
    print(
        f"[KEM CLIENT] Connecting to "
        f"{server_ip}:{KEM_PORT} "
        f"| Algorithm: {alg}"
    )

    t_start = time.perf_counter()

    kem = oqs.KeyEncapsulation(alg)
    public_key = kem.generate_keypair()

    client = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM,
    )

    client.connect(
        (server_ip, KEM_PORT)
    )

    disable_nagle(client)

    send_framed(
        client,
        public_key,
    )

    ciphertext = recv_framed(client)

    if ciphertext is None:
        raise ConnectionError(
            "Server disconnected before sending ciphertext"
        )

    shared_secret = kem.decap_secret(
        ciphertext
    )

    t_end = time.perf_counter()

    handshake_ms = (
        t_end - t_start
    ) * 1000

    client.close()
    kem.free()

    aes_key = shared_secret[:32]

    print(
        f"[KEM CLIENT] Handshake done in "
        f"{handshake_ms:.3f} ms"
    )

    print(
        f"[KEM CLIENT] Public key {len(public_key)} bytes "
        f"| Ciphertext {len(ciphertext)} bytes"
    )

    return aes_key, handshake_ms


# ─────────────────────────────────────────────
# O2 — BARE TCP BASELINE
# ─────────────────────────────────────────────

def run_baseline_server(listen_ip):
    """
    Bare TCP server.

    Performs the same basic request/reply network shape without
    performing any key exchange.
    """
    print(
        f"[TCP SERVER] Listening on "
        f"{listen_ip}:{KEM_PORT} "
        f"| Baseline (no crypto)"
    )

    server = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM,
    )

    server.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1,
    )

    server.bind(
        (listen_ip, KEM_PORT)
    )

    server.listen(1)

    conn, addr = server.accept()
    disable_nagle(conn)

    request = recv_framed(conn)

    if request is None:
        raise ConnectionError(
            "Client disconnected before sending baseline request"
        )

    send_framed(
        conn,
        BASELINE_PONG,
    )

    conn.close()
    server.close()

    print(
        "[TCP SERVER] Baseline round trip served"
    )


def run_baseline_client(server_ip):
    """
    Measure the TCP/network harness floor.

    Timing includes:
        TCP connect
        one framed request
        one framed reply

    No cryptography is performed.
    """
    print(
        f"[TCP CLIENT] Connecting to "
        f"{server_ip}:{KEM_PORT} "
        f"| Baseline (no crypto)"
    )

    t_start = time.perf_counter()

    client = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM,
    )

    client.connect(
        (server_ip, KEM_PORT)
    )

    disable_nagle(client)

    send_framed(
        client,
        BASELINE_PING,
    )

    reply = recv_framed(client)

    if reply is None:
        raise ConnectionError(
            "Server closed before replying"
        )

    t_end = time.perf_counter()

    handshake_ms = (
        t_end - t_start
    ) * 1000

    client.close()

    print(
        f"[TCP CLIENT] Handshake done in "
        f"{handshake_ms:.3f} ms"
    )

    return handshake_ms


# ─────────────────────────────────────────────
# O2 — X25519 CLASSICAL BASELINE
# ─────────────────────────────────────────────

def run_x25519_server(listen_ip):
    """
    Classical X25519 server.

    IMPORTANT:
    Warm-up happens BEFORE accepting the measured connection so that
    one-time cryptography/OpenSSL initialization does not inflate the
    client's measured handshake latency.
    """
    if not _HAVE_X25519:
        raise RuntimeError(
            "X25519 requested but the 'cryptography' "
            "package is not installed"
        )

    print(
        "[X25519 SERVER] Warming up backend..."
    )

    warmup_x25519()

    print(
        f"[X25519 SERVER] Listening on "
        f"{listen_ip}:{KEM_PORT} "
        f"| Classical baseline"
    )

    server = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM,
    )

    server.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1,
    )

    server.bind(
        (listen_ip, KEM_PORT)
    )

    server.listen(1)

    conn, addr = server.accept()
    disable_nagle(conn)

    client_pub_bytes = recv_framed(conn)

    if client_pub_bytes is None:
        raise ConnectionError(
            "Client disconnected before sending public key"
        )

    private_key = X25519PrivateKey.generate()

    public_bytes = (
        private_key
        .public_key()
        .public_bytes(
            Encoding.Raw,
            PublicFormat.Raw,
        )
    )

    client_pub = (
        X25519PublicKey
        .from_public_bytes(
            client_pub_bytes
        )
    )

    shared_secret = private_key.exchange(
        client_pub
    )

    send_framed(
        conn,
        public_bytes,
    )

    conn.close()
    server.close()

    aes_key = shared_secret[:32]

    print(
        "[X25519 SERVER] Shared secret established"
    )

    return aes_key


def run_x25519_client(server_ip):
    """
    Classical X25519 client.

    Warm-up is performed before t_start.

    The measured region then matches the intended KEM measurement:

        keypair generation
        TCP connect
        public key up
        server computation/public key down
        shared-secret derivation
    """
    if not _HAVE_X25519:
        raise RuntimeError(
            "X25519 requested but the 'cryptography' "
            "package is not installed"
        )

    print(
        "[X25519 CLIENT] Warming up backend..."
    )

    warmup_x25519()

    print(
        f"[X25519 CLIENT] Connecting to "
        f"{server_ip}:{KEM_PORT} "
        f"| Classical baseline"
    )

    # Measurement begins only after backend warm-up.
    t_start = time.perf_counter()

    private_key = X25519PrivateKey.generate()

    public_bytes = (
        private_key
        .public_key()
        .public_bytes(
            Encoding.Raw,
            PublicFormat.Raw,
        )
    )

    client = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM,
    )

    client.connect(
        (server_ip, KEM_PORT)
    )

    disable_nagle(client)

    send_framed(
        client,
        public_bytes,
    )

    server_pub_bytes = recv_framed(
        client
    )

    if server_pub_bytes is None:
        raise ConnectionError(
            "Server disconnected before sending public key"
        )

    server_pub = (
        X25519PublicKey
        .from_public_bytes(
            server_pub_bytes
        )
    )

    shared_secret = private_key.exchange(
        server_pub
    )

    t_end = time.perf_counter()

    handshake_ms = (
        t_end - t_start
    ) * 1000

    client.close()

    aes_key = shared_secret[:32]

    print(
        f"[X25519 CLIENT] Handshake done in "
        f"{handshake_ms:.3f} ms"
    )

    return aes_key, handshake_ms


# ─────────────────────────────────────────────
# ENCRYPTED MESSAGE SERVER
# ─────────────────────────────────────────────

def run_message_server(listen_ip, aes_key):
    print(
        f"[MSG SERVER] Listening on "
        f"{listen_ip}:{MESSAGE_PORT} ..."
    )

    server = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM,
    )

    server.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1,
    )

    server.bind(
        (listen_ip, MESSAGE_PORT)
    )

    server.listen(1)

    conn, addr = server.accept()
    disable_nagle(conn)

    while True:
        package = recv_framed(conn)

        if package is None:
            print(
                "[MSG SERVER] Connection closed."
            )
            break

        if package == QUIT_MARKER:
            print(
                "[MSG SERVER] Received QUIT."
            )
            break

        plaintext = aes_decrypt(
            aes_key,
            package,
        )

        print(
            f"[MSG SERVER] Decrypted: "
            f"'{plaintext}'"
        )

    conn.close()
    server.close()


# ─────────────────────────────────────────────
# ENCRYPTED MESSAGE CLIENT
# ─────────────────────────────────────────────

def run_message_client(server_ip, aes_key):
    print(
        f"[MSG CLIENT] Connecting to "
        f"{server_ip}:{MESSAGE_PORT} ..."
    )

    client = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM,
    )

    client.connect(
        (server_ip, MESSAGE_PORT)
    )

    disable_nagle(client)

    messages = [
        "Hello from h1 — this message is post-quantum secured!",
        "Key exchange complete.",
        "AES-GCM encryption active.",
    ]

    for msg in messages:
        package = aes_encrypt(
            aes_key,
            msg,
        )

        send_framed(
            client,
            package,
        )

        print(
            f"[MSG CLIENT] Sent: '{msg}'"
        )

    send_framed(
        client,
        QUIT_MARKER,
    )

    client.close()


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

if __name__ == "__main__":

    if len(sys.argv) < 3:
        print(
            "Usage: python3 host_agent.py "
            "[server|client] [ip_address] [algorithm]"
        )
        print(
            "Default algorithm: Kyber512"
        )
        sys.exit(1)

    role = sys.argv[1]
    ip = sys.argv[2]

    alg = (
        sys.argv[3]
        if len(sys.argv) >= 4
        else "Kyber512"
    )

    if role not in (
        "server",
        "client",
    ):
        print(
            "Role must be 'server' or 'client'"
        )
        sys.exit(1)

    print(
        f"[CONFIG] Role: {role} "
        f"| IP: {ip} "
        f"| Algorithm: {alg}"
    )

    # ─────────────────────────────────────
    # O2: bare TCP baseline
    # ─────────────────────────────────────

    if alg == "NONE":

        if role == "server":
            run_baseline_server(ip)
        else:
            run_baseline_client(ip)

        sys.exit(0)

    # ─────────────────────────────────────
    # O2: classical X25519 baseline
    # ─────────────────────────────────────

    if alg == "X25519":

        if role == "server":
            aes_key = run_x25519_server(ip)
        else:
            aes_key, _ = run_x25519_client(ip)

        print(
            "\n[SUCCESS] Shared secret established! "
            "Starting encrypted channel...\n"
        )

        if role == "server":
            run_message_server(
                ip,
                aes_key,
            )
        else:
            run_message_client(
                ip,
                aes_key,
            )

        sys.exit(0)

    # ─────────────────────────────────────
    # PQC KEM
    # ─────────────────────────────────────

    if alg not in oqs.get_enabled_kem_mechanisms():
        print(
            f"[ERROR] '{alg}' is not enabled "
            f"in this liboqs build."
        )
        sys.exit(1)

    if role == "server":

        aes_key, _ = run_kem_server(
            ip,
            alg,
        )

        print(
            "\n[SUCCESS] Shared secret established! "
            "Starting encrypted channel...\n"
        )

        run_message_server(
            ip,
            aes_key,
        )

    else:

        aes_key, _ = run_kem_client(
            ip,
            alg,
        )

        print(
            "\n[SUCCESS] Shared secret established! "
            "Sending encrypted messages...\n"
        )

        run_message_client(
            ip,
            aes_key,
        )
