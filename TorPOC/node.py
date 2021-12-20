import socket
import threading

class Node:
	def __init__(self, host_ip: str, port: int, key: str):
		self.ip = host_ip
		self.key = key
		self.port = port

	def handle_client(self, connection: socket.socket):
		while True:
			try:
				client_msg = connection.recv(1024)
			except ConnectionAbortedError:
				print("oh no")
				break
			port_to_get = client_msg.decode()
			print(port_to_get)
			if port_to_get.isnumeric() and int(port_to_get) == self.port:
				connection.send(self.key.encode())
			else:
				with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
					s.connect((self.ip, int(port_to_get)))
					s.send(port_to_get.encode())
					connection.send(s.recv(1024))

	def run(self):
		# configure a socket that listens to clients
		s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
		s.bind((self.ip, self.port))
		s.listen()

		#create a thread for each clients
		while True:
			conn, addr = s.accept()
			print("new connection: {}".format(addr))
			thread = threading.Thread(target=self.handle_client, args=(conn, ))
			thread.start()