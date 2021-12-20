import socket
import random
HOST = '127.0.0.1' 

available_nodes = [2004, 2005, 2006]
private_keys = []

print("CLIENT")
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    # firstley we have to get all keys
    # connect to the guard node
    s.connect((HOST, available_nodes[0]))

    # get public key from 3rd node
    s.send("2006".encode("utf-8"))
    private_keys.append(s.recv(1024).decode())

    # get key from 2nd mode
    s.send("2005".encode("utf-8"))
    private_keys.append(s.recv(1024).decode())

    # get key from node1
    s.send("2004".encode("utf-8"))
    private_keys.append(s.recv(1024).decode())

    print(private_keys)
