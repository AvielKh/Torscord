import json
import socket
import threading

HOST = '127.0.0.1'
PORT = 12345

class Server:
    def __init__(self):
        pass

    def handle_client(self, connection: socket.socket, curr_logged: list, logs: dict):
        client_msg = connection.recv(socket.SO_RCVBUF).decode()
        x = client_msg.split("#")
        for i in x:
            print(i)
        if x[0] == "login":
            if not x[1]:
                connection.send("name can't be blank idiot".encode())
                return

            if any(not c.isalnum() for c in x[1]):
                connection.send("no symbols in your name please".encode())
                return
            
            if x[1] in curr_logged:
                connection.send("already logged in".encode())
                return

            curr_logged.append(x[1])
            print(curr_logged)
            connection.send("successful".encode())
        elif x[0] == "online":
            coa = curr_logged[:]
            coa.remove(x[1])
            connection.send(json.dumps(coa).encode())
        elif x[0] == "getlog":
            if x[2] +"$"+ x[1] in logs.keys() or x[1] +"$"+ x[2] in logs.keys():
                if x[1] +"$"+ x[2] in logs.keys():
                    mainlog = logs[x[1] +"$"+ x[2]]
                else:
                    mainlog = logs[x[2] +"$"+ x[1]]

                connection.send(json.dumps(mainlog).encode())
            else:
                print("hello world")
                connection.send("not found".encode())
        elif x[0] == "messagesend":
            if x[2] +"$"+ x[1] in logs.keys() or x[1] +"$"+ x[2] in logs.keys():
                print(logs)
                if x[1] +"$"+ x[2] in logs.keys():
                    mainlog = logs[x[1] +"$"+ x[2]]
                else:
                    mainlog = logs[x[2] +"$"+ x[1]]
                print(mainlog)
                mainlog.append([x[1], x[3]])
                connection.send(json.dumps(mainlog).encode())
            else:
                logs[x[1] + "$" + x[2]] = [(x[1], x[3])]
                print(logs[x[1] + "$" + x[2]])
                connection.send(json.dumps(logs[x[1] + "$" + x[2]]).encode())


    def run(self, host, port):
        # configure a socket that listens to clients
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.bind((host, port))
        s.listen()
        print("main server is running...")
        curr_logged = []
        logs = {}
        # create a thread for each clients
        while True:
            conn, addr = s.accept()
            print("new connection: {}".format(addr))
            thread = threading.Thread(target=self.handle_client, args=(conn, curr_logged, logs))
            thread.start()


def main():
    server = Server()
    server.run(HOST, PORT)


if __name__ == '__main__':
    main()
