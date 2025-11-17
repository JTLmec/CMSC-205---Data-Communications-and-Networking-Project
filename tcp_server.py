import socket

# Create a TCP socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind to localhost and a port
server.bind(('localhost', 5050))

# Listen for incoming connections
server.listen(1)
print("Server listening on port 5050..")

# Accept a connection
conn, addr = server.accept()
print(f"Connected by {addr}")

# Send a message
conn.sendall(b"Welcome! TCP connection established.")

# Receive message from client
data = conn.recv(1024)
print(f"Received from client: {data.decode()}")

# Close the connection
conn.close()