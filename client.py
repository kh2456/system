# Usage:  python3 simple_client.py hello.txt

import socket
import sys

name = sys.argv[1]

SERVER_IP = "127.0.0.1"

c = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

c.connect((SERVER_IP, 8080))
print("Connected to server")

c.send(name.encode())
c.recv(1024)

# Read data and send it
f = open(name, "rb")
while True:
    data = f.read(4096)          
    if not data:                 
        break
    c.sendall(data)              
f.close()
print("File sent")

c.close()
