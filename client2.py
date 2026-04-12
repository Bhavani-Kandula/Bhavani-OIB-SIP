import socket
import threading

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client.connect(('localhost', 12345))

# Receive messages
def receive():
    while True:
        try:
            message = client.recv(1024).decode()
            print("\nFriend:", message)
        except:
            break

# Send messages
def send():
    while True:
        message = input()
        client.send(message.encode())

# Run both simultaneously
threading.Thread(target=receive).start()
threading.Thread(target=send).start()