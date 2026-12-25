import socket
import time

serverAddressPort = ("127.0.0.1", 20001)
bufferSize = 1024
n = int(input("Enter the number of sequential requests to send (n): "))

UDPClientSocket = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)

# INCREASE CLIENT BUFFER: Set to 2MB (2097152 bytes)
UDPClientSocket.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, 2097152)

UDPClientSocket.settimeout(5.0) # Longer timeout for heavy traffic

print(f"Phase 1: Sending {n} requests...")

for i in range(n):
    msg = str(i).encode()
    UDPClientSocket.sendto(msg, serverAddressPort)
    # A microscopic delay (0.01ms) prevents the hardware from choking
    time.sleep(0.00001) 

print("Phase 2: Receiving...")

received_count = 0
for i in range(n):
    try:
        data, addr = UDPClientSocket.recvfrom(bufferSize)
        received_count += 1
    except socket.timeout:
        break

print(f"\n--- Final Results ---")
print(f"Total Sent: {n}")
print(f"Total Received: {received_count}")
print(f"Success Rate: {(received_count/n)*100:.2f}%")