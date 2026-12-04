import socket

server=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)

server.bind(('localhost',5000))

print("UDP server is waiting to connect..")

data,addr=server.recvfrom(1024)

n=int(data.decode())
temp=n
power=len(str(n))
total=0
while temp>0:
    digit=temp%10
    total+=digit**power
    temp//=10
if total==n:
    result="Armstrong"
else:
    result="not a Armstrong"
server.sendto(result.encode(),addr)
server.close()