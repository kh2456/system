import socket

# 1. Create socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
print("Server socket (TCP) created\n")

# 2. Bind
s.bind(("192.168.5.140", 8080))      
print("Binded to IP: 192.168.5.140\n")

# 3. Listen
s.listen(10)
print("listening from client\n")

# 4. Accept
c, addr = s.accept()
print("accepting the client data\n")

# 5. Send / Receive
data = c.recv(1024).decode()          
print("Recieved data:", data)

c.send("32".encode())

# 6. Close
c.close()
s.close()
