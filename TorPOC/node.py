import RSA
import socket
import threading
from Organizer import deserialize, serialize, Codes, Message
BITS = 1024

class Node:
    def __init__(self, host_ip: str, port: int):
        self.ip = host_ip
        self.keys = RSA.get_keys(BITS)
        self.port = port

    def handle_client(self, connection: socket.socket):
        while True:
            try:
                client_msg = connection.recv(1024)
            except ConnectionAbortedError:
                print("oh no")
                break
            if len(client_msg[:8].decode()) == 0:
                continue
            data = deserialize(client_msg)
            if data.port == self.port:
                _funcs[data.code](self, connection, data)
            else:
                with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                    s.connect(("127.0.0.1", data.port))
                    s.send(client_msg)
                    connection.send(s.recv(socket.SO_RCVBUF))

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


def _key_request(self: Node, connection: socket.socket, data: Message):
    connection.send(serialize(Message(
        code=Codes.KEY_RESPONSE,
        public=self.keys.e,
        mod=self.keys.n
    )))


def _decrypt_forward_request(self: Node, connection: socket.socket, data: Message):
    pass

_funcs = {
    Codes.KEY_REQUEST: _key_request
}