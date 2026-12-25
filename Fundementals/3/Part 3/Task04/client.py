import socket

# Configuration
serverAddressPort = ("127.0.0.1", 20001)
bufferSize = 1024

# n is the number of requests to send (you can change this to test limits)
n = int(input("Enter the number of sequential requests to send (n): "))

# Create a UDP socket
UDPClientSocket = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)

# Set a timeout (e.g., 2 seconds) so it doesn't wait forever if packets drop
UDPClientSocket.settimeout(2.0)

print(f"Phase 1: Sending {n} sequential requests...")

# Phase 1: Send n requests without waiting for replies
for i in range(n):
    msg = str(i)
    bytesToSend = str.encode(msg)
    UDPClientSocket.sendto(bytesToSend, serverAddressPort)

print("Phase 2: Sending complete. Now listening for replies...")

# Phase 2: Start listening to the replies and printing them out
received_count = 0
for i in range(n):
    try:
        # Receiving the echoed number from the server   
        msgFromServer = UDPClientSocket.recvfrom(bufferSize)
        print("Received: {}".format(msgFromServer[0].decode()))
        received_count += 1
    except socket.timeout:
        # This will trigger if a packet is lost and the buffer is empty
        print(f"Packet loss detected or timeout reached at request {i}.")
        break

print(f"\nExperiment Summary:")
print(f"Total packets sent: {n}")
print(f"Total packets received: {received_count}")
print(f"Packets lost: {n - received_count}")