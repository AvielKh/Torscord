import socket
import thread
from abc import abstractmethod

class Router:
    def __init__(self, src_ip, src_port, name="Router"):
        self.s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.name = name
        self.src_ip = src_ip
        self.src_port = src_port
    
    @abstractmethod
    def handle_client(connection):
        pass

    def run(self):
        # configure a socket that listens to clients
        self.s.bind((self.src_ip, self.src_port))
        self.s.listen()
        print(self.name + " is running...")

		#create a thread for each clients
        while True:
            conn, addr = self.s.accept()
            print("new connection: {}".format(addr))
            thread.start_new_thread( self.handle_client, conn)