import socket

# 1. Create socket
c = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
print("Client socket (TCP) created\n")

# 2. Connect to Server
c.connect(("192.168.5.140", 8080))    # same IP as the server
print("Connected to IP: 192.168.5.140, port 8080\n")

# 3. Send / Receive
c.send("What's 7 x 5 ?\n".encode())

data = c.recv(1024).decode()
print("Recieved Answer:", data)

# 4. Close
c.close()
