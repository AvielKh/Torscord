from base64 import decode
import socket
import Security
import Organizer
HOST = '127.0.0.1'
SERVER_PORT = 12345

available_nodes = [2004, 2005, 2006]
mykeys = Security.get_keys()

def _encrypt_message(msg, pattern, dst):
    if len(pattern) != 3: return msg
    sec1, id1 = Security.diffie_hellman(HOST, pattern[0], mykeys)
    sec2, id2 = Security.diffie_hellman(HOST, pattern[1], mykeys)
    sec3, id3 = Security.diffie_hellman(HOST, pattern[2], mykeys)

    aes1 = Security.create_aes(sec1)
    aes2 = Security.create_aes(sec2)
    aes3 = Security.create_aes(sec3)

    en1 = Organizer.serialize(Organizer.Message(
        Security.Codes.DECRYPT_AND_FORWARD_REQUEST, dst, id3, aes3.nonce,
        emsg=Security.encrypt(msg, aes3)
    ))
    en2 = Organizer.serialize(Organizer.Message(
        Security.Codes.DECRYPT_AND_FORWARD_REQUEST, pattern[2], id2, aes2.nonce,
        emsg=Security.encrypt(en1, aes2)
    ))
    return Organizer.serialize(Organizer.Message(
        Security.Codes.DECRYPT_AND_FORWARD_REQUEST, pattern[1], id1, aes1.nonce,
        emsg=Security.encrypt(en2, aes1)
    )), [(aes1, sec1), (aes2, sec2), (aes3, sec3)]

def _decrypt_response(res, req_data: list):
    for i in req_data:
        res = Security.decrypt(res, Security.int_key_to_bytes(i[1]), i[0].nonce)
    return res
    
def send_message(msg):
    emsg, reqdata = _encrypt_message(msg, available_nodes, SERVER_PORT)

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sk:
        sk.connect((HOST, 2004))
        sk.send(emsg)
        x = sk.recv(socket.SO_RCVBUF)
        return _decrypt_response(x, reqdata)