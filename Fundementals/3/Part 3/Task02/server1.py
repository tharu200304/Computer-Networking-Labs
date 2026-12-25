import socket

localIP = "127.0.0.1"
localPort = 20001 # Unique port for Server 1
bufferSize = 1024

UDPServerSocket = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)
UDPServerSocket.bind((localIP, localPort))

print("UDP Server 1 listening on port 20001")

while True:
    message, address = UDPServerSocket.recvfrom(bufferSize)
    print(f"Server 1 received: {message.decode()}")
    UDPServerSocket.sendto(str.encode("Reply from Server 1"), address)