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
    #recive data from client
    data = clientsocket.recv(1024)
    print("Received from client:", data.decode('utf-8'))
    #echo back to client
    if data:
        clientsocket.send(data)
    clientsocket.close()
    