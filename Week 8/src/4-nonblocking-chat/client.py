import socket
import sys
from time import sleep
from nonblocking_readline import nonblocking_readline
port = 9876
ip = '127.0.0.1'

def handle_connection(sock):
    sock.setblocking(False)
    while(True):
        keytext = nonblocking_readline()
        if keytext is None:
            sock.close()
            sys.exit()

        if keytext != "":
            encoded_text = keytext.encode()
            try:
                sock.sendall(encoded_text)
            except BrokenPipeError:
                print("remote site disconnected")
                sock.close()
                return

        try:
            encoded_text = sock.recv(1024)
            if len(encoded_text) == 0:
                print("remote site disconnected")
                sock.close()
                break
            text = encoded_text.decode().rstrip("\r\n")
            print(">>", text, "<<")
        except ConnectionResetError:
            print("remote site disconnected")
            sock.close()
            break
        except BlockingIOError:
            sleep(0.2)

if __name__ == "__main__":
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    while True:
        try:
            sock.connect( (ip, port) )
            break
        except ConnectionRefusedError:
            print("waiting for server...")
            sock.close()
            sock = socket.socket(socket.AF_INET, \
                                 socket.SOCK_STREAM)
            sleep(1)
    print("Connected to server. Type a message and press Enter:")
    handle_connection(sock)
