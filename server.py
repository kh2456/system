# Usage:  python3 simple_server.py

import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

s.bind(("0.0.0.0", 8080))

s.listen(10)
print("Waiting for client...")

c, addr = s.accept()
print("Client connected:", addr)

name = c.recv(1024).decode()
print("Receiving file:", name)

c.send("OK".encode())

# Receive the file data and save it
f = open("received_" + name, "wb")
while True:
    data = c.recv(4096)          
    if not data:                
        break
    f.write(data)                
f.close()

print("File saved as received_" + name)

c.close()
s.close()
