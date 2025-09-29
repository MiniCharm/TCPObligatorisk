#TPC Server
from socket import *
import threading
import random
import json
serverport=33
serverSocket= socket(AF_INET, SOCK_STREAM)
serverSocket.bind(('',serverport))
serverSocket.listen(5)
print('The server is ready to recive')

#{"Command":"Add","num1":"1","num2":"3"}
#{"Command":"Subtract","num1":"1","num2":"3"}
#{"Command":"Random","num1":"1","num2":"30"}
#{"Command":"exit"}

def Service(socket:socket):
    while True:
        dictonary = json.loads(socket.recv(1024).decode().strip())
        if dictonary["Command"]=="exit":
            break
        elif dictonary["Command"]=="Random":
            response: str = str(int(random.randint(int(dictonary["num1"]),int(dictonary["num2"]))))
        
        elif dictonary["Command"]=="Add":
            response = str(int(dictonary["num1"])+int(dictonary["num2"]))
            print(f'send back: {response}'.encode())
        elif dictonary["Command"]=="Subtract":
            response = str(int(dictonary["num1"])-int(dictonary["num2"]))
        else:
            socket.send(f'Command not recognised\n'.encode())
            print(f'Command not recognised')
        
        resultDic = {"Result": response}
        socket.send(json.dumps(resultDic).encode())
    socket.close()
    print(f'Connection closed')

while True:
    connectionSocket, addr = serverSocket.accept()
    print( f'connection establiched with{addr}')
    threading.Thread(target=Service, args=(connectionSocket,)).start()
    #Service(connectionSocket)