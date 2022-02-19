import socket
import RSA
from Organizer import deserialize, serialize, Codes, Message
HOST = '127.0.0.1' 

available_nodes = [2004, 2005, 2006]
public_keys = []
mykeys = RSA.get_keys()
    
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    # connect to the guard node
    s.connect((HOST, available_nodes[0]))
    # get key from node1
    s.send(serialize(Message(Codes.KEY_REQUEST, 2004, msg="Key please")))
    res = deserialize(s.recv(socket.SO_RCVBUF))
    if res.code == Codes.KEY_RESPONSE:
        key = RSA.to_public_key(res.public_key, res.modulus)
        y = RSA.encrypt("Hello".encode(), key)
        print(y)
        s.send(serialize(Message(Codes.DECRYPT_REQUEST, 2004, encoded=y)))
        x = deserialize(s.recv(socket.SO_RCVBUF))
        print(x.message)

    # send message encrypted with the key