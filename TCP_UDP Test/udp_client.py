import socket

# Create UDP socket
client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

server_address = ('localhost', 5051)

# Send message
client.sendto(b"Hello UDP server!", server_address)

# Receive response
data, addr = client.recvfrom(1024)
print(f"Server says: {data.decode()}")

client.close()