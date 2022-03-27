import node as Node

HOST = "127.0.0.1"
PORT = 2005
	
def main():
	node = Node.Node(HOST, PORT)
	node.run()

if __name__ == "__main__":
	main()