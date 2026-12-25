import socket

# Define server address and settings
localIP = "127.0.0.1"
localPort = 20001
bufferSize = 1024
msgFromServer = "Hello UDP Client"
bytesToSend = str.encode(msgFromServer)

# Create a datagram socket
UDPServerSocket = socket.socket(family=socket.AF_INET, type=socket.SOCK_DGRAM)

# Allow quick restart on the same port (best-effort on Windows)
UDPServerSocket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# Bind to address and ip
try:
    UDPServerSocket.bind((localIP, localPort))
except OSError as exc:
    if getattr(exc, "winerror", None) == 10048:
        raise SystemExit(
            f"Port {localPort} is already in use. Stop the other server or change localPort."
        ) from exc
    raise

print("UDP server up and listening") 

# Listen for incoming datagrams 
while (True):
    bytesAddressPair = UDPServerSocket.recvfrom(bufferSize) 
    message = bytesAddressPair[0] 
    address = bytesAddressPair[1] 

    clientMsg = "Message from Client: {}".format(message) 
    clientIP = "Client IP Address: {}".format(address) 
    
    print(clientMsg) 
    print(clientIP) 

    # Sending a reply to client 
    UDPServerSocket.sendto(bytesToSend, address)