import socket

# Define the server's local address and port
localIP = "127.0.0.1"
localPort = 20001
bufferSize = 1024

# Create a datagram socket (UDP) [cite: 32-33]
UDPServerSocket = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)

# Bind the socket to the IP and Port [cite: 35]
UDPServerSocket.bind((localIP, localPort))

print("Task 04: Sequential Number Server is up and listening...")

while True:
    # 1. Receive the number and the client's address
    bytesAddressPair = UDPServerSocket.recvfrom(bufferSize)
    message = bytesAddressPair[0]
    address = bytesAddressPair[1]

    # Optional: Print to terminal to see the process
    print(f"Received {message.decode()} from {address}")

    # 2. Return the exact same number back to the client
    UDPServerSocket.sendto(message, address)