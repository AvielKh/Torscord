import Security
import socket
import threading
from Organizer import deserialize, serialize, Codes, Message

class Node:
    def __init__(self, host_ip: str, port: int):
        self.ip = host_ip
        self.keys = Security.get_keys()
        self.port = port
        self.mem = {}

    def handle_client(self, connection: socket.socket):
        while True:
            try:
                client_msg = connection.recv(socket.SO_RCVBUF)
            except ConnectionAbortedError:
                print("oh no")
                break
            if len(client_msg[:8]) == 0:
                continue
            data = deserialize(client_msg)
            print(data.code)
            _funcs[data.code](self, connection, data)

    def run(self):
        # configure a socket that listens to clients
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.bind((self.ip, self.port))
        s.listen()

        # create a thread for each clients
        while True:
            conn, addr = s.accept()
            print("new connection: {}".format(addr))
            thread = threading.Thread(target=self.handle_client, args=(conn, ))
            thread.start()


def _exchange(node: Node, connection: socket.socket, data: Message):
    secret = node.keys.get_secret(data.message)
    ids = len(node.mem)
    node.mem[ids] = secret
    connection.send(serialize(Message(Codes.EXCHANGE_RESPONSE,
                                      ids, msg=node.keys.get_shareable())))


def _decrypt_and_return(node: Node, connection: socket.socket, data: Message):
    x = Security.decrypt(data.emessage, Security.int_key_to_bytes(node.mem[data.args[0]]), data.args[1])
    connection.send(serialize(Message(Codes.DECRYPT_AND_RETURN_RESPONSE, msg=x.decode())))


def _decrypt_and_forward(node: Node, connection: socket.socket, data: Message):
    dstport = data.args[0]
    secretid = data.args[1]
    nonce = data.args[2]
    x = Security.decrypt(data.emessage, Security.int_key_to_bytes(node.mem[secretid]), nonce)
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sk:
        sk.connect(("127.0.0.1", dstport))
        sk.send(x)
        dt = sk.recv(socket.SO_RCVBUF)
        connection.send(Security.encrypt2(dt, Security.int_key_to_bytes(node.mem[secretid]), nonce))


_funcs = {
    Codes.EXCHANGE_REQUEST: _exchange,
    Codes.DECRYPT_AND_RETURN_REQUEST: _decrypt_and_return,
    Codes.DECRYPT_AND_FORWARD_REQUEST: _decrypt_and_forward
}
