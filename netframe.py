"""
netframe.py — length-prefixed message framing over TCP sockets.

Why this exists:
    TCP is a stream of bytes, not a stream of messages. A single call to
    sock.recv(4096) returns however many bytes happen to have arrived, which
    may be less than one full message (or more than one).

    Small KEMs like Kyber512 have ciphertexts under 1 KB, so their messages
    almost always arrive in a single segment and a naive recv() appears to
    work. Larger KEMs like FrodoKEM-1344 have ciphertexts over 20 KB, which
    are split across many TCP segments. A naive recv() then returns a
    truncated JSON string and json.loads() fails.

    The fix is framing: every message is preceded by a fixed-size header
    giving its length in bytes. The receiver reads the header, then loops
    until it has read exactly that many bytes.

Wire format:
    [ 4 bytes: unsigned big-endian length N ][ N bytes: UTF-8 JSON payload ]
"""

import json
import socket
import struct

# 4-byte unsigned big-endian integer. "!" means network byte order.
HEADER_FORMAT = "!I"
HEADER_SIZE = struct.calcsize(HEADER_FORMAT)

# Refuse absurd lengths so a corrupt header cannot make us allocate forever.
# 16 MB is far above the largest liboqs public key + ciphertext combination.
MAX_MESSAGE_SIZE = 16 * 1024 * 1024


def send_message(sock, payload):
    """
    Send one dictionary as a length-prefixed JSON message.

    sock:    a connected socket
    payload: a dict (or anything json.dumps can handle)
    """
    body = json.dumps(payload).encode("utf-8")

    if len(body) > MAX_MESSAGE_SIZE:
        raise ValueError(
            "Message of %d bytes exceeds the %d byte limit"
            % (len(body), MAX_MESSAGE_SIZE)
        )

    header = struct.pack(HEADER_FORMAT, len(body))

    # sendall loops internally until every byte is handed to the OS,
    # so unlike send() it will not silently transmit a partial message.
    sock.sendall(header + body)


def receive_message(sock):
    """
    Receive one length-prefixed JSON message and return it as a dictionary.

    Blocks until the complete message has arrived. Raises ConnectionError
    if the peer disconnects partway through.
    """
    header = _receive_exactly(sock, HEADER_SIZE)
    (length,) = struct.unpack(HEADER_FORMAT, header)

    if length > MAX_MESSAGE_SIZE:
        raise ValueError(
            "Peer announced a %d byte message, which exceeds the limit" % length
        )

    body = _receive_exactly(sock, length)
    return json.loads(body.decode("utf-8"))


def _receive_exactly(sock, num_bytes):
    """
    Read exactly num_bytes from the socket, looping until they have all
    arrived. This is the part that a single recv() call gets wrong.
    """
    chunks = []
    bytes_received = 0

    while bytes_received < num_bytes:
        chunk = sock.recv(min(num_bytes - bytes_received, 65536))

        # An empty bytes object means the peer closed the connection.
        if not chunk:
            raise ConnectionError(
                "Connection closed after %d of %d expected bytes"
                % (bytes_received, num_bytes)
            )

        chunks.append(chunk)
        bytes_received += len(chunk)

    return b"".join(chunks)


def disable_nagle(sock):
    """
    Turn off Nagle's algorithm for this socket.

    Nagle's algorithm delays small outgoing packets so they can be combined
    with later ones. That is good for bulk transfer and bad for latency
    benchmarking, because it adds delay that has nothing to do with the
    cryptography being measured. Call this on every socket used for timing.
    """
    sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
