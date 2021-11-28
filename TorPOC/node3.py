import socket
import threading

ServerSideSocket = socket.socket()
HOST = '127.0.0.1'
PORT = 2006

SERVER_HOST = '127.0.0.1'
SERVER_PORT = 12345

class Node:
	def __init__(self):
		pass
	
	def handle_client(self, connection: socket.socket):
		server_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
		try:
			server_sock.connect((SERVER_HOST, SERVER_PORT))
		except ConnectionRefusedError:
			print("Error: server is not avaliable")
		
		while True:
			# recive data from client and send it to server
			try:
				client_msg = connection.recv(1024)
			except ConnectionAbortedError:
				break
			server_sock.sendall(client_msg)
			# recive data from server and send it to client
			try:
				server_msg = server_sock.recv(1024)
			except:
				break
			connection.sendall(server_msg)

		connection.close()

	def run(self, host, port):
		# configure a socket that listens to clients
		s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
		s.bind((host, port))
		s.listen()
		print("node 3 is running...")

		#create a thread for each clients
		while True:
			conn, addr = s.accept()
			print("new connection: {}".format(addr))
			thread = threading.Thread(target=self.handle_client, args=(conn, ))
			thread.start()
	
def main():
	node = Node()
	node.run(HOST, PORT)

if __name__ == "__main__":
	main()
