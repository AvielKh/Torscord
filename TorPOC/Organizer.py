from enum import Enum
import json
from typing_extensions import Self
# [16 bits - dst port][message]

class Codes(Enum):
    KEY_REQUEST = 2
    KEY_RESPONSE = 102

def serialize(code: int, port: int, public: int, mod: int, message: str):
    if type(message) == bytes: message = message.decode()
    return "{0}{1}{2}".format(format(code, 'b').zfill(8),
     format(port, 'b').zfill(16), "".join((format(m, 'b').zfill(8) for m in list(ord(x) for x in message)))).encode()

def binary_to_text(binary):
    l = []
    while binary:
        x = binary[0:8]
        binary = binary.removeprefix(x)
        l.append(x)
    return "".join(chr(int(r,2)) for r in l)

def deserialize(data):
    if type(data) == bytes:
        data = data.decode()
    code = int(data[:8], 2)
    port = int(data[8:24], 2)
    message = binary_to_text(data[24:])
    return Message(code=code,port=port,msg=message)

class Message:    
    def __init__(self, code: int, port: int, public: int, mod: int, msg: str) -> None:
        self.code = code
        self.port = port
        self.public_key = public
        self.modulus = mod
        self.message = msg
        

