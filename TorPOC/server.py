import socket
import threading
from typing import ValuesView

HOST = '127.0.0.1'
PORT = 12345

class Server:
	def __init__(self):
		pass
	
	def handle_client(self, connection: socket.socket):
            while True:
                client_msg = connection.recv(1024)
                connection.sendall(client_msg)
                if client_msg == None or client_msg.decode().lower() == "quit":
                    break
            connection.close()

	def run(self, host, port):
		# configure a socket that listens to clients
		s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
		s.bind((host, port))
		s.listen()
		print("main server is running...")

		#create a thread for each clients
		while True:
			conn, addr = s.accept()
			print("new connection: {}".format(addr))
			thread = threading.Thread(target=self.handle_client, args=(conn, ))
			thread.start()

def main():
    server = Server()
    server.run(HOST,PORT)

if __name__ == '__main__':
    main()