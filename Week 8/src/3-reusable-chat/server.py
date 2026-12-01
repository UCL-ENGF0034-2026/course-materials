import socket
import sys

port = 9876

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind( ('', port) )
sock.listen(1)
print(f"Listening on port {port}...")

while True:
    newsock, addr = sock.accept()
    print(f"Client connected from {addr}")

    while(True):
        try:
            encoded_text = newsock.recv(1024)
        except ConnectionResetError:
            print("remote site disconnected")
            newsock.close()
            break
        if len(encoded_text) == 0:
            print("remote site disconnected")
            newsock.close()
            break
        text = encoded_text.decode()
        print(">>", text, "<<")
