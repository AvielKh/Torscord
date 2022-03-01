import socket
import Security
import Organizer
HOST = '127.0.0.1'

available_nodes = [2004, 2005, 2006]
mykeys = Security.get_keys()
msg = "oh hi"
sec, id = Security.diffie_hellman(HOST, 2004, mykeys)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sk:
    sk.connect((HOST, 2004))
    result, nonce = Security.encrypt(msg, Security.int_key_to_bytes(sec))
    x = Organizer.serialize(Organizer.Message(
        Organizer.Codes.DECRYPT_AND_RETURN_REQUEST, id, nonce, emsg=result))
    sk.send(x)
    y = Organizer.deserialize(sk.recv(socket.SO_RCVBUF))
    print(y.message)
