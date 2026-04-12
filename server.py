import socket

# Create socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind to IP and port
server.bind(('localhost', 12345))

# Listen for connections
server.listen(2)
print("Server is waiting for connections...")

clients = []

while len(clients) < 2:
    client, addr = server.accept()
    print(f"Connected to {addr}")
    clients.append(client)

print("Both clients connected!")

# Chat loop
while True:
    for client in clients:
        try:
            message = client.recv(1024)
            if not message:
                continue
            
            # Send to other client
            for c in clients:
                if c != client:
                    c.send(message)
        except:
            pass