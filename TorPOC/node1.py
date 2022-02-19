from node import Node

HOST = '127.0.0.1'
PORT = 2004
	
def main():
	node = Node(HOST, PORT)
	node.run()

if __name__ == "__main__":
	main()
	