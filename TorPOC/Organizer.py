from enum import Enum
import json
# [16 bits - dst port][message]

class Codes(Enum):
    KEY_REQUEST = 2
    KEY_RESPONSE = 102

def serialize(code: int, port: int, public=0, mod=0, message=""):
    if code == Codes.KEY_RESPONSE.value:
        pubenc = format(public, 'b')
        modenc = format(mod, 'b')
        return (format(code, 'b').zfill(8) + format(port, 'b').zfill(16) +
        format(len(pubenc), 'b').zfill(16) + pubenc + format(len(modenc), 'b').zfill(16) + modenc).encode()
    else:
        return "{0}{1}{2}".format(format(code, 'b').zfill(8), format(port, 'b').zfill(16), message).encode()

def deserialize(data):
    if type(data) == bytes:
        data = data.decode()
    code = int(data[:8], 2)
    port = int(data[8:24], 2)
    if Codes.KEY_RESPONSE.value == code:
        publen = int(data[24:40], 2)
        pub = int(data[40:40+publen],2)
        modlen = int(data[40+publen:56+publen], 2)
        mod = int(data[56+publen:modlen+publen+56],2)
        return Message(code, port, pub, mod, data[modlen+publen+56:])
    else:
        message = data[24:]
        return Message(code=code,port=port,msg=message)

class Message:
    def __init__(self, code: int, port: int, public=0, mod=0, msg="") -> None:
        self.code = code
        self.port = port
        self.public_key = public
        self.modulus = mod
        self.message = msg
        

