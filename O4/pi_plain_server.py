import socket

HOST = "0.0.0.0"
PORT = 9200

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen(5)

print(f"Pi plaintext server listening on {PORT}")

while True:
    conn, addr = server.accept()
    try:
        data = conn.recv(4096)
        conn.sendall(b"OK")
    finally:
        conn.close()

