import socket

#create a socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#create a server
Host = socket.gethostname()
Port = 1234
s.bind((Host, Port))

#make queue of 5
s.listen(5)

while True:
    clientsocket , address = s.accept()
    print(f"Connection from {address} has been established!")
    