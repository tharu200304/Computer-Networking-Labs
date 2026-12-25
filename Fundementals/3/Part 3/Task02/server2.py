import socket

localIP = "127.0.0.1"
localPort = 20002 # Unique port for Server 2
bufferSize = 1024

UDPServerSocket = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)
UDPServerSocket.bind((localIP, localPort))

print("UDP Server 2 listening on port 20002")

while True:
    message, address = UDPServerSocket.recvfrom(bufferSize)
    print(f"Server 2 received: {message.decode()}")
    UDPServerSocket.sendto(str.encode("Reply from Server 2"), address)