import socket
import RSA
from Organizer import deserialize, serialize, Codes, Message
HOST = '127.0.0.1'

available_nodes = [2004, 2005, 2006]
public_keys = []
mykeys = RSA.get_keys()
msg = "oh hi"

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    # connect to the guard node
    s.connect((HOST, available_nodes[0]))
    # request from node 3
    s.send(serialize(Message(Codes.KEY_REQUEST, 2006)))
    public_keys.append(deserialize(s.recv(socket.SO_RCVBUF)).get_public_key())
    # request from node 2
    s.send(serialize(Message(Codes.KEY_REQUEST, 2005)))
    public_keys.append(deserialize(s.recv(socket.SO_RCVBUF)).get_public_key())
    # request from node 1
    s.send(serialize(Message(Codes.KEY_REQUEST, 2004)))
    public_keys.append(deserialize(s.recv(socket.SO_RCVBUF)).get_public_key())

    # we got all the public keys!
    print(public_keys)
    x = RSA.encrypt(msg.encode(), public_keys[2])
    y = RSA.encrypt(x, public_keys[1])
    #z = RSA.encrypt(y, public_keys[0]) 
    print(y)
