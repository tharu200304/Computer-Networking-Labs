import socket

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect((socket.gethostname(), 1234))

#send message to server
message = "Hello, Server!"
s.send(bytes(message, 'utf-8'))
#receive echo from server
data = s.recv(1024)
print("Received from server:", data.decode('utf-8'))