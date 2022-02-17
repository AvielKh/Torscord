from enum import Enum


class Codes(Enum):
    KEY_REQUEST = 2
    DECRYPT_REQUEST = 3
    KEY_RESPONSE = 102
    DECRYPT_RESPONSE = 103


class Message:
    def __init__(self, code: Codes, port=0, public=0, mod=0, msg="") -> None:
        self.code = code
        self.port = port
        self.public_key = public
        self.modulus = mod
        self.message = msg


""" ---------- ser functions ---------- """


def _key_response_ser(msg: Message):
    pubenc = format(msg.public_key, 'b')
    modenc = format(msg.modulus, 'b')
    return (format(msg.code.value, 'b').zfill(8) + format(msg.port, 'b').zfill(16) +
            format(len(pubenc), 'b').zfill(16) + pubenc + format(len(modenc), 'b').zfill(16) + modenc).encode()


def _key_request_ser(msg: Message):
    return "{0}{1}{2}".format(format(msg.code.value, 'b').zfill(8), format(msg.port, 'b').zfill(16), msg.message).encode()


""" ---------- des functions ---------- """


def _key_response_des(code: Codes, port: int, data: str) -> Message:
    publen = int(data[24:40], 2)
    pub = int(data[40:40+publen], 2)
    modlen = int(data[40+publen:56+publen], 2)
    mod = int(data[56+publen:modlen+publen+56], 2)
    return Message(code, port, pub, mod, data[modlen+publen+56:])


def _key_request_des(code: Codes, port: int, data: str) -> Message:
    return Message(code, port, msg=data[24:])


# functions dictionaries
_ser_funcs = {
    Codes.KEY_REQUEST: _key_request_ser,
    Codes.KEY_RESPONSE: _key_response_ser
}

_des_funcs = {
    Codes.KEY_REQUEST: _key_request_des,
    Codes.KEY_RESPONSE: _key_response_des
}


""" ---------- main functions ---------- """


def serialize(msg: Message) -> bytes:
    return _ser_funcs[msg.code](msg)


def deserialize(data) -> Message:
    if type(data) == bytes:
        data = data.decode()
    code = Codes(int(data[:8], 2))
    port = int(data[8:24], 2)
    return _des_funcs[code](code, port, data)
