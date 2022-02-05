from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

def get_keys(bits=1024):
	return RSA.generate(bits)

def encrypt(msg, pubKey):
	if type(msg) != bytes:
		msg.encode()
	encryptor = PKCS1_OAEP.new(pubKey)
	encrypted = encryptor.encrypt(msg)
	return encrypted

def decrypt(encrypted, keyPair):
	try:
		decryptor = PKCS1_OAEP.new(keyPair)
		decrypted = decryptor.decrypt(encrypted)
		return decrypted
	except:
		return "Something went wrong"


# use example:
"""
keyPair = get_keys(1024)
pubKey = keyPair.publickey()
msg = 'A message for encryption'
x = encrypt(msg.encode(), pubKey)
y = decrypt(msg, keyPair)
"""