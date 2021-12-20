import node as Node

HOST = '127.0.0.1'
PORT = 2006
mykey = "omegakey"

def main():
	node = Node.Node(HOST, PORT, mykey)
	node.run()

if __name__ == "__main__": 
	main()