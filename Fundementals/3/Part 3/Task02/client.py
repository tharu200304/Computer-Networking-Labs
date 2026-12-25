import socket

# Define both server addresses
server1 = ("127.0.0.1", 20001)
server2 = ("127.0.0.1", 20002)
bufferSize = 1024

UDPClientSocket = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)

# Send to Server 1
UDPClientSocket.sendto(str.encode("Hello Server 1"), server1)
msg1, addr1 = UDPClientSocket.recvfrom(bufferSize)
print(msg1.decode())

# Send to Server 2
UDPClientSocket.sendto(str.encode("Hello Server 2"), server2)
msg2, addr2 = UDPClientSocket.recvfrom(bufferSize)
print(msg2.decode())