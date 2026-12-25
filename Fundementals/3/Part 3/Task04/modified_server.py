import socket

localIP = "127.0.0.1"
localPort = 20001
bufferSize = 1024

UDPServerSocket = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)

# INCREASE SERVER BUFFER: Set to 2MB (2097152 bytes)
UDPServerSocket.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 2097152)

UDPServerSocket.bind((localIP, localPort))

print("Server ready with expanded buffer...")

while True:
    message, address = UDPServerSocket.recvfrom(bufferSize)
    # Echo the number back
    UDPServerSocket.sendto(message, address)