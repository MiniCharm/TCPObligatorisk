from socket import *
clientSocket = socket(AF_INET,SOCK_STREAM)
clientSocket.connect(('localhost',33))

while True:
    request = input('Enter request')
    clientSocket.send(request.encode())
    respnse =clientSocket.recv(1024).decode()
    
    if request.lower()=='exit':
        print('exiting client')
        break

    request = input('Enter numbers')
    clientSocket.send(request.encode())
    respnse =clientSocket.recv(1024).decode()
    print(f'response form server:{respnse}')

clientSocket.close()