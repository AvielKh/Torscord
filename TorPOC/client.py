from Crypto.Cipher import AES
import Security
from Organizer import deserialize, serialize, Codes, Message
HOST = '127.0.0.1'

available_nodes = [2004, 2005, 2006]
mykeys = Security.get_keys()
msg = "oh hi"
sec = Security.diffie_hellman(HOST, 2004, mykeys)

key = sec.to_bytes(256, 'little', signed=False)[0:32]

x = AES.new(key, AES.MODE_EAX)
y = x.encrypt("hellow".encode())
print(y)
x = AES.new(key, AES.MODE_EAX, x.nonce)
print(x.decrypt(y).decode())