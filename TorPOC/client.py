import socket
import RSA
import Organizer
HOST = '127.0.0.1' 

available_nodes = [2004, 2005, 2006]
public_keys = []
mykeys = RSA.get_keys()

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    # firstly we have to get all keys
    # connect to the guard node
    s.connect((HOST, available_nodes[0]))

    # get key from node1
    s.send(Organizer.serialize(Organizer.Codes.KEY_REQUEST.value, 2004))
    res = Organizer.deserialize(s.recv(socket.SO_RCVBUF))
    if res.code == Organizer.Codes.KEY_RESPONSE.value:
        print(res.public_key)
        print(res.modulus)
        key = RSA.to_public_key(res.public_key, res.modulus)
        y = RSA.encrypt("Hello".encode(), key)
        print(y)

    # send message encrypted with the key

    print(public_keys)
