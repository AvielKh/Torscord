from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

def get_keys(bits=1024):
	return RSA.generate(bits)

def encrypt(msg: bytes, pubKey: RSA.RsaKey):
	if type(msg) != bytes:
		msg.encode()
	encryptor = PKCS1_OAEP.new(pubKey)
	return encryptor.encrypt(msg)

def decrypt(encrypted, keyPair):
	try:
		return PKCS1_OAEP.new(keyPair).decrypt(encrypted)
	except:
		print("decrypt error")
		return "Something went wrong"

def to_public_key(pub, mod):
	return RSA.RsaKey(n=mod, e=pub)

# use example:
"""
keyPair = get_keys(1024)
pubKey = keyPair.publickey()
msg = 'A message for encryption'
x = encrypt(msg.encode(), pubKey)
y = decrypt(msg, keyPair)
"""