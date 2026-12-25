import socket

# Configuration
serverAddressPort = ("127.0.0.1", 20001)
bufferSize = 1024

# 1. Create a standard UDP socket
UDPClientSocket = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)

# 2. Use connect() to associate the socket with the server 
# This is a local operation that sets a 'default' destination.
UDPClientSocket.connect(serverAddressPort)
print(f"Socket 'connected' to {serverAddressPort}")

# 3. Try sending/receiving with send() and recv()
# These work now because the socket has a fixed destination.
print("\n--- Testing send() and recv() ---")
UDPClientSocket.send(str.encode("Message via send()"))
data_recv = UDPClientSocket.recv(bufferSize)
print(f"Received via recv(): {data_recv.decode()}")

# 4. Try sending/receiving with sendto() and recvfrom()
# These still work as usual.
print("\n--- Testing sendto() and recvfrom() ---")
UDPClientSocket.sendto(str.encode("Message via sendto()"), serverAddressPort)
data_recvfrom, addr = UDPClientSocket.recvfrom(bufferSize)
print(f"Received via recvfrom() from {addr}: {data_recvfrom.decode()}")

UDPClientSocket.close()