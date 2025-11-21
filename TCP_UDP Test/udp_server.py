import socket

# Create UDP socket
server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Bind to localhost:5051
server.bind(('localhost', 5051))
print("UDP Server listening on port 5051...")

while True:
    data, addr = server.recvfrom(1024)
    print(f"Received from {addr}: {data.decode()}")

    # Send response
    server.sendto(b"UDP ACK received!", addr)