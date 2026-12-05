"""
Listens for sensor messages from the Pico and prints them as they arrive.
Deliberately minimal — this exists to prove the path works end to end.
"""

import socket
import time

LISTEN_ADDRESS = "0.0.0.0"   # accept connections on any interface
LISTEN_PORT = 9000

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((LISTEN_ADDRESS, LISTEN_PORT))
server.listen(5)

print("Listening on port", LISTEN_PORT)
print("Press Ctrl+C to stop.")

try:
    while True:
        connection, client_address = server.accept()

        message = connection.recv(1024)

        timestamp = time.strftime("%H:%M:%S")
        print(timestamp, "from", client_address[0], "->", message.decode())

        connection.sendall(b"OK")
        connection.close()
except KeyboardInterrupt:
    print("\nStopping.")
    server.close()
