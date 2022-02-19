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
			if len(client_msg[:8].decode()) == 0: continue
			data = deserialize(client_msg)
			print(data.code)
			port_to_get = data.port
			print(port_to_get)
			if int(port_to_get) == self.port:
				if data.code == Codes.KEY_REQUEST:
					connection.send(serialize(Message(
						code=Codes.KEY_RESPONSE,
						public=self.keys.e,
						mod=self.keys.n
					)))
				elif data.code == Codes.DECRYPT_REQUEST:
					connection.send(serialize(Message(
						code=Codes.DECRYPT_RESPONSE,
						msg=RSA.decrypt(data.encoded,self.keys)
					)))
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