import node as Node

HOST = '127.0.0.1'
PORT = 2004
mypublic = "OLA"
	
def main():
	node = Node.Node(HOST, PORT, mypublic)
	node.run()

if __name__ == "__main__":
	main()
