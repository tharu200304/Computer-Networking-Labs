import socket

#create a socket
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

Host = socket.gethostname()
Port = 1234
s.bind((Host, Port))

s.listen(5)

while True:
    clientsocket , address = s.accept()
    print(f"Connection from {address} has been established!")
    #send a welcome message to the client
    clientsocket.send(bytes("Welcome to the server","utf-8"))