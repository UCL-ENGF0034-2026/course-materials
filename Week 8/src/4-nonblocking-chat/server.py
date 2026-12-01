import socket
import sys
from client import handle_connection

port = 9876

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind( ('', port) )
sock.listen(1)
print(f"Listening on port {port}...")

while True:
    newsock, addr = sock.accept()
    print(f"Client connected from {addr}. Type a message and press Enter:")
    handle_connection(newsock)
