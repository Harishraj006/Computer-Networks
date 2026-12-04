import socket

client=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

client.connect(('localhost',5000))

n=input("Enter a number : ")

client.send(n.encode())

result=client.recv(1024).decode()

print(result)

client.close()