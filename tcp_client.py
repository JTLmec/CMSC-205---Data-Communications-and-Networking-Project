import socket

# Create TCP socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to the server
client.connect(('localhost', 5050))

# Receive message from server
data = client.recv(1024)
print(f"Server says: {data.decode()}")

# Send a message to server
client.sendall(b"Hello, server! Client is connected.")

# Close the connection
client.close()