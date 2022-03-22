import socket
import random
from Organizer import Codes, Message, deserialize, serialize
from Crypto.Cipher import AES

class Keys:
	def __init__(self, prime: int, root: int, secret: int) -> None:
		self.g = root
		self.p = prime
		self.s = secret

	def get_shareable(self):
		return pow(self.g, self.s, self.p)

	def get_secret(self, n):
		return pow(int(n), self.s, self.p)

_PRIME_GROUP = 32317006071311007300338913926423828248817941241140239112842009751400741706634354222619689417363569347117901737909704191754605873209195028853758986185622153212175412514901774520270235796078236248884246189477587641105928646099411723245426622522193230540919037680524235519125679715870117001058055877651038861847280257976054903569732561526167081339361799541336476559160368317896729073178384589680639671900977202194168647225871031411336429319536193471636533209717077448227988588565369208645296636077250268955505928362751121174096972998068410554359584866583291642136218231078990999448652468262416972035911852507045361090559
_GENERATOR = 2
_MODE = AES.MODE_EAX

def get_keys():
	return Keys(_PRIME_GROUP, _GENERATOR, random.randint(pow(2, 255), pow(2, 256)))

def encode(msg):
	try:
		return msg.encode()
	except:
		return msg

def create_aes(key: int):
	return AES.new(int_key_to_bytes(key), _MODE)

def encrypt(msg, aes):
	return aes.encrypt(encode(msg))

def encrypt2(msg, key, nonce):
	return AES.new(key, _MODE, nonce=nonce).encrypt(encode(msg))

def decrypt(encrypted: bytes, key: bytes, nonce):
	try:
		return AES.new(key, _MODE, nonce).decrypt(encrypted)
	except:
		print("decrypt error")
		return "Something went wrong"

def decrypt2(encryped: bytes, aes):
	return aes.decrypt(encryped)

def diffie_hellman(host: str ,port: int, key: Keys):
	with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
		# connect to the guard node
		s.connect((host, port))
		s.send(serialize(Message(Codes.EXCHANGE_REQUEST, msg=str(key.get_shareable()))))
		res = deserialize(s.recv(socket.SO_RCVBUF))
		return key.get_secret(res.message), res.args[0]

def int_key_to_bytes(key: int) -> bytes:
	return key.to_bytes(256, 'little', signed=False)[0:32]