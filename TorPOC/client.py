import socket

HOST = '127.0.0.1' 
PORT = 2004

print("CLIENT")
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((HOST, PORT))
    while True:
        data = input("Enter text['quit' to quit]: ")
        s.sendall(data.encode('utf8'))
        try:
            data = s.recv(1024).decode()
            if (data.lower() == "quit"):
                break
            else:
                print('Received', data)
        except:
            print("server stoped working.")
            break