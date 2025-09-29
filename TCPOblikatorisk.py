#TPC Server
from socket import *
import threading
import random
serverport=33
serverSocket= socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('',serverport))
serverSocket.listen(5)
print('The server is ready to recive')

def GetNumbers(socket: socket):
    socket.send(f'Indput numbers'.encode())
    message= socket.recv(1014).decode()
    print(f'Recived message:{message}')
    listOfNumbers=message.split(" ")
    print(listOfNumbers)
    return listOfNumbers

def Service(socket:socket):
    while True:
        message = socket.recv(1024).decode().strip()
        if message=="exit":
            break
        elif message=="Random":
            listOfNumbers = GetNumbers(socket)
            response: str = str(int(random.randint(int(listOfNumbers[0]),int(listOfNumbers[1]))))
        
        elif message=="Add":
            listOfNumbers = GetNumbers(socket)
            response: str = str(int(listOfNumbers[0])+int(listOfNumbers[1]))
            print(f'send back: {response}'.encode())
        elif message=="Subtract":
            listOfNumbers = GetNumbers(socket)
            response: str = str(int(listOfNumbers[0])-int(listOfNumbers[1]))
        else:
            socket.send(f'Command not recognised\n'.encode())
            print(f'Command not recognised')
        message+="\n"

        socket.send(response.encode())
    socket.close()
    print(f'Connection closed')

while True:
    connectionSocket, addr = serverSocket.accept()
    print( f'connection establiched with{addr}')
    threading.Thread(target=Service, args=(connectionSocket,)).start()
    #Service(connectionSocket)