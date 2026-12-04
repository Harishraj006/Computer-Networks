import socket

client=socket.socket(socket.AF_INET,socket.SOCK_DGRAM)

n=input("Enter a number")

client.sendto(n.encode() , ('localhost',5000))

result,addr=client.recvfrom(1024)

print("result : " ,result.decode())

client.close()