from enum import Enum
from operator import truediv
import RSA

# data global byte size
BIT_SIZE_CODE = 8
BIT_SIZE_PORT = 16
BITS_SIZE_PUBLIC = 16
BITS_SIZE_MODULUS = 16


class Codes(Enum):
    KEY_REQUEST = 2
    DECRYPT_FORWARD_REQUEST = 3
    KEY_RESPONSE = 102
    DECRYPT_FORWARD_RESPONSE = 103


class Message:
    def __init__(self, code: Codes, port=0, public=0, mod=0, msg="", encoded=b"") -> None:
        if type(msg) == bytes:
            msg = bytes(msg).decode()
        if type(encoded) == str:
            encoded = str(encoded).encode()
        self.code: Codes = code
        self.port: int = port
        self.public: int = public
        self.modulus: int = mod
        self.message: str = msg
        self.encoded: bytes = encoded

    def get_public_key(self):
        if self.modulus != 0 and self.public != 0:
            return RSA.to_public_key(self.public, self.modulus)

# side functions
def _is_decodeable(msg):
    try:
        msg.decode()
        return True
    except UnicodeError:
        return False


""" ---------- ser functions ---------- """


def _key_response_ser(msg: Message):
    pubenc = format(msg.public, 'b')
    modenc = format(msg.modulus, 'b')
    return (format(msg.code.value, 'b').zfill(BIT_SIZE_CODE) + format(len(pubenc), 'b').zfill(BITS_SIZE_PUBLIC)
            + pubenc + format(len(modenc), 'b').zfill(BITS_SIZE_MODULUS) + modenc).encode()


def _key_request_ser(msg: Message):
    return "{0}{1}{2}".format(format(msg.code.value, 'b').zfill(BIT_SIZE_CODE), format(msg.port, 'b').zfill(BIT_SIZE_PORT), msg.message).encode()


def _decrypt_forward_request_ser(msg: Message):
    pass


def _decrypt_forward_response_ser(msg: Message):
    pass


""" ---------- des functions ---------- """


def _key_response_des(code: Codes, data: str) -> Message:
    publen = int(data[BIT_SIZE_CODE:BIT_SIZE_CODE + BITS_SIZE_PUBLIC], 2)
    pub = int(data[BIT_SIZE_CODE + BITS_SIZE_PUBLIC:BIT_SIZE_CODE +
                   BITS_SIZE_PUBLIC + publen], 2)
    modlen = int(data[BIT_SIZE_CODE + BITS_SIZE_PUBLIC + publen:BIT_SIZE_CODE +
                      BITS_SIZE_PUBLIC + BITS_SIZE_MODULUS + publen], 2)
    mod = int(data[BIT_SIZE_CODE + BITS_SIZE_PUBLIC + BITS_SIZE_MODULUS +
                   publen: modlen + publen + BIT_SIZE_CODE
                   + BITS_SIZE_PUBLIC + BITS_SIZE_MODULUS], 2)
    return Message(code, 0, pub, mod, data[modlen +
                                           publen + BIT_SIZE_CODE + BITS_SIZE_PUBLIC + BITS_SIZE_MODULUS:])


def _key_request_des(code: Codes, data: str) -> Message:
    return Message(code, port=int(data[8:24], 2), msg=data[24:])


def _decrypt_forward_request_des(code: Codes, data: str) -> Message:
    msg = Message(code, int(data[BIT_SIZE_CODE:BIT_SIZE_PORT + BIT_SIZE_CODE], 2))
    dec = RSA.decrypt(data[BIT_SIZE_PORT + BIT_SIZE_CODE:])
    if _is_decodeable(dec):
        msg.message = dec
        return msg
    else:
        msg.encoded = dec
        return msg


def _decrypt_forward_response_des(code: Codes, data: str) -> Message:
    pass


# functions dictionaries
_ser_funcs = {
    Codes.KEY_REQUEST: _key_request_ser,
    Codes.KEY_RESPONSE: _key_response_ser,
    Codes.DECRYPT_FORWARD_REQUEST: _decrypt_forward_request_ser,
    Codes.DECRYPT_FORWARD_RESPONSE: _decrypt_forward_response_ser
}

_des_funcs = {
    Codes.KEY_REQUEST: _key_request_des,
    Codes.KEY_RESPONSE: _key_response_des,
    Codes.DECRYPT_FORWARD_REQUEST: _decrypt_forward_request_des,
    Codes.DECRYPT_FORWARD_RESPONSE: _decrypt_forward_response_des
}


""" ---------- main functions ---------- """


def serialize(msg: Message) -> bytes:
    return _ser_funcs[msg.code](msg)


def deserialize(data: bytes) -> Message:
    code = Codes(int(data[:BIT_SIZE_CODE], 2))
    return _des_funcs[code](code, data)
