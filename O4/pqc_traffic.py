"""
pqc_traffic.py

Generates the benign_pqc class for the O4 dataset: an IoT node performing
a post-quantum key exchange and sending one encrypted sensor reading, over
and over, each time on a fresh connection.

Runs on both machines, like host_agent.py does:
    On the VM (receiver):  python3 pqc_traffic.py server 0.0.0.0
    On the Pi (sender):    python3 pqc_traffic.py client 10.175.66.209 --alg ML-KEM-768

Why one connection per reading:
    The flow extractor counts one connection as one flow. A long-lived
    session carrying a thousand readings is a single flow, which is
    useless as a class. Connecting, handshaking, sending, and closing
    each time makes every reading its own flow.

Why this is separate from host_agent.py:
    host_agent.py is validated benchmark code for O1 and O2, and it binds
    port 9000, which pico_server.py also uses. Running both at once during
    parallel capture would fail on "address already in use". This file
    uses port 9100 and leaves the benchmark harness alone.

Why the whole exchange is on one connection:
    host_agent.py splits handshake and messages across two ports, which
    produces two flows per exchange. Here the handshake and the encrypted
    reading share one connection, so the mapping stays one reading, one
    flow.
"""

import argparse
import random
import socket
import struct
import sys
import time

import oqs
from Crypto.Cipher import AES


# ─────────────────────────────────────────────
# CONFIGURATION
# ─────────────────────────────────────────────

DEFAULT_PORT = 9100
MAX_MESSAGE = 16 * 1024 * 1024

# Length-prefix header: 4-byte unsigned integer, network byte order.
HEADER_FORMAT = "!I"
HEADER_SIZE = struct.calcsize(HEADER_FORMAT)


# ─────────────────────────────────────────────
# FRAMED SOCKET I/O
# ─────────────────────────────────────────────
# Same framing as host_agent.py. TCP delivers a byte stream, not messages,
# so a single recv() may return part of a message or several at once. This
# matters enormously here: a Classic McEliece public key runs to hundreds
# of kilobytes and will never arrive in one read.

def send_framed(sock, data_bytes):
    """Send a payload prefixed with its 4-byte length."""
    if len(data_bytes) > MAX_MESSAGE:
        raise ValueError(f"Message of {len(data_bytes)} bytes is too large")

    header = struct.pack(HEADER_FORMAT, len(data_bytes))
    sock.sendall(header + data_bytes)


def recv_exactly(sock, num_bytes):
    """
    Read exactly num_bytes, looping until they have all arrived.
    Returns None if the peer disconnects before any bytes are read.
    """
    chunks = []
    received = 0

    while received < num_bytes:
        chunk = sock.recv(min(num_bytes - received, 65536))

        if not chunk:
            if received == 0:
                return None
            raise ConnectionError(
                f"Connection closed after {received} of {num_bytes} bytes"
            )

        chunks.append(chunk)
        received += len(chunk)

    return b"".join(chunks)


def recv_framed(sock):
    """Receive one length-prefixed payload. Returns None on clean close."""
    header = recv_exactly(sock, HEADER_SIZE)
    if header is None:
        return None

    (length,) = struct.unpack(HEADER_FORMAT, header)
    if length > MAX_MESSAGE:
        raise ValueError(f"Peer announced a {length} byte message; refusing")

    body = recv_exactly(sock, length)
    if body is None:
        raise ConnectionError("Connection closed mid-message")

    return body


# ─────────────────────────────────────────────
# AES-GCM
# ─────────────────────────────────────────────
# Matches host_agent.py's layout exactly: 16-byte nonce, 16-byte tag,
# then ciphertext.

def aes_encrypt(key, plaintext):
    """Encrypt a string with AES-256-GCM. Returns nonce + tag + ciphertext."""
    cipher = AES.new(key, AES.MODE_GCM)
    ciphertext, tag = cipher.encrypt_and_digest(plaintext.encode())
    return cipher.nonce + tag + ciphertext


def aes_decrypt(key, package):
    """Decrypt a package produced by aes_encrypt. Returns the string."""
    nonce = package[:16]
    tag = package[16:32]
    ciphertext = package[32:]
    cipher = AES.new(key, AES.MODE_GCM, nonce=nonce)
    return cipher.decrypt_and_verify(ciphertext, tag).decode()


# ─────────────────────────────────────────────
# SENSOR READINGS
# ─────────────────────────────────────────────

def make_reading():
    """
    Build one fake sensor reading with a varying length.

    The variation matters. If every benign flow carried an identical
    payload, the class would be one data point repeated hundreds of times,
    and any claim that the detector generalises would be hollow.
    """
    temperature = round(20.0 + random.uniform(-5.0, 5.0), 2)
    humidity = round(50.0 + random.uniform(-15.0, 15.0), 2)
    tag = "x" * random.randint(0, 40)
    return f"temp={temperature},humid={humidity},tag={tag}"


# ─────────────────────────────────────────────
# RECEIVER  (runs on the VM)
# ─────────────────────────────────────────────

def run_server(listen_ip, port, quiet):
    """
    Accept connections forever, one reading each.

    The client announces which KEM it is using at the start of every
    connection, so the algorithm can be varied between sessions without
    restarting this server.
    """
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((listen_ip, port))
    server.listen(5)

    print(f"PQC receiver listening on {listen_ip}:{port}")
    print("Press Ctrl+C to stop.")

    handled = 0

    try:
        while True:
            connection, client_address = server.accept()
            try:
                handle_one_exchange(connection, client_address, quiet)
                handled += 1
            except (ConnectionError, ValueError, OSError) as error:
                # One bad connection should never take down a capture
                # session that is meant to run unattended for minutes.
                print(f"  connection from {client_address[0]} failed: {error}")
            finally:
                connection.close()
    except KeyboardInterrupt:
        print(f"\nStopping. Handled {handled} exchanges.")
        server.close()


def handle_one_exchange(connection, client_address, quiet):
    """
    Serve one client: read the algorithm name, encapsulate against their
    public key, send the ciphertext back, then decrypt one reading.
    """
    algorithm_bytes = recv_framed(connection)
    if algorithm_bytes is None:
        return

    algorithm = algorithm_bytes.decode()

    public_key = recv_framed(connection)
    if public_key is None:
        raise ConnectionError("Client sent no public key")

    kem = oqs.KeyEncapsulation(algorithm)
    try:
        ciphertext, shared_secret = kem.encap_secret(public_key)
        send_framed(connection, ciphertext)

        package = recv_framed(connection)
        if package is None:
            raise ConnectionError("Client sent no reading")

        plaintext = aes_decrypt(shared_secret[:32], package)
    finally:
        kem.free()

    if not quiet:
        timestamp = time.strftime("%H:%M:%S")
        print(f"{timestamp} {algorithm} from {client_address[0]} -> {plaintext}")


# ─────────────────────────────────────────────
# SENDER  (runs on the Pi)
# ─────────────────────────────────────────────

def send_one_reading(server_ip, port, algorithm):
    """
    Open a fresh connection, do a full KEM handshake, send one encrypted
    reading, close. This whole function is exactly one flow.
    """
    kem = oqs.KeyEncapsulation(algorithm)
    connection = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        public_key = kem.generate_keypair()

        connection.connect((server_ip, port))

        send_framed(connection, algorithm.encode())
        send_framed(connection, public_key)

        ciphertext = recv_framed(connection)
        if ciphertext is None:
            raise ConnectionError("Server sent no ciphertext")

        shared_secret = kem.decap_secret(ciphertext)

        reading = make_reading()
        send_framed(connection, aes_encrypt(shared_secret[:32], reading))

        return True
    finally:
        connection.close()
        kem.free()


def run_client(server_ip, port, algorithm, duration, gap_ms, jitter_ms):
    """Send readings for a fixed number of seconds, one connection each."""
    if algorithm not in oqs.get_enabled_kem_mechanisms():
        print(f"'{algorithm}' is not enabled in this liboqs build.")
        sys.exit(1)

    print(f"Sending to {server_ip}:{port} using {algorithm}")
    print(f"Running for {duration}s, roughly one connection every {gap_ms} ms.")

    start = time.time()
    sent = 0
    failed = 0

    while time.time() - start < duration:
        try:
            send_one_reading(server_ip, port, algorithm)
            sent += 1
        except (ConnectionError, OSError) as error:
            failed += 1
            print(f"  send failed: {error}")
            # Back off so a dead server does not spin this loop at full
            # speed, which would itself look like attack traffic.
            time.sleep(1.0)

        actual_gap = gap_ms + random.randint(-jitter_ms, jitter_ms)
        time.sleep(max(actual_gap, 0) / 1000.0)

    elapsed = time.time() - start
    print(f"Done. Sent {sent}, failed {failed}, in {elapsed:.1f}s.")
    print(f"That is roughly {sent} flows for the benign_pqc class.")


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Generate or receive PQC-encrypted benign traffic."
    )
    parser.add_argument("role", choices=["server", "client"])
    parser.add_argument("ip", help="Listen address for server, target for client.")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    parser.add_argument("--alg", default="ML-KEM-768",
                        help="KEM to use. Vary this between sessions.")
    parser.add_argument("--duration", type=int, default=240,
                        help="Client only: seconds to keep sending.")
    parser.add_argument("--gap", type=int, default=500,
                        help="Client only: milliseconds between connections.")
    parser.add_argument("--jitter", type=int, default=250,
                        help="Client only: random variation on the gap.")
    parser.add_argument("--quiet", action="store_true",
                        help="Server only: do not print every reading.")

    args = parser.parse_args()

    if args.role == "server":
        run_server(args.ip, args.port, args.quiet)
    else:
        run_client(args.ip, args.port, args.alg,
                   args.duration, args.gap, args.jitter)


if __name__ == "__main__":
    main()
