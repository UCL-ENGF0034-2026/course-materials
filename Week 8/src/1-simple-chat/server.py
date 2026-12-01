import socket

port = 9876

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind( ('', port) )
sock.listen(1)
print(f"Listening on port {port}...")

newsock, addr = sock.accept()
print(f"Client connected from {addr}")

while(True):
    encoded_text = newsock.recv(1024)
    text = encoded_text.decode()
    print(">>", text, "<<")
