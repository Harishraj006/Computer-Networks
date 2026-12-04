import socket

server=socket.socket(socket.AF_INET,socket.SOCK_STREAM)

server.bind(('localhost',5000))

server.listen(1)

conn,addr=server.accept()

print("server waiting for user input..")

data=conn.recv(1024).decode()

r=int(data)
area = 3.14*r*r


conn.send(str(area).encode())

conn.close()
server.close()