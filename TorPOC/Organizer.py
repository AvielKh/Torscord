from enum import Enum

# data global byte size
BIT_SIZE_CODE = 8
BIT_SIZE_PORT = 16


class Codes(Enum):
    EXCHANGE_REQUEST = 32
    EXCHANGE_RESPONSE = 132


class Message:
    def __init__(self, code: Codes, port=0, msg="") -> None:
        if type(msg) != str:
            msg = str(msg)

        self.code: Codes = code
        self.port: int = port
        self.message: str = msg

# side functions


def _is_decodeable(msg: bytes):
    try:
        msg.decode()
        return True
    except UnicodeError:
        return False
 

def _header_converter(msg: Message) -> str:
    return format(msg.code.value, 'b').zfill(BIT_SIZE_CODE)


""" ---------- ser functions ---------- """


def _exchange_request_ser(msg: Message) -> bytes:
    return (_header_converter(msg) + msg.message).encode()


def _exchange_response_ser(msg: Message) -> bytes:
    return (_header_converter(msg) + msg.message).encode()


""" ---------- des functions ---------- """


def _exchange_request_des(code: Codes, data: bytes) -> Message:
    if _is_decodeable(data):
        data = data.decode()
    return Message(code, msg=data[BIT_SIZE_CODE:])


def _exchange_response_des(code: Codes, data: bytes) -> Message:
    if _is_decodeable(data):
        data = data.decode()
    return Message(code, msg=data[BIT_SIZE_CODE:])


# functions dictionaries
_ser_funcs = {
    Codes.EXCHANGE_REQUEST: _exchange_request_ser,
    Codes.EXCHANGE_RESPONSE: _exchange_response_ser
}

_des_funcs = {
    Codes.EXCHANGE_REQUEST: _exchange_request_des,
    Codes.EXCHANGE_RESPONSE: _exchange_response_des
}


""" ---------- main functions ---------- """


def serialize(msg: Message) -> bytes:
    return _ser_funcs[msg.code](msg)


def deserialize(data: bytes) -> Message:
    code = Codes(int(data[:BIT_SIZE_CODE], 2))
    return _des_funcs[code](code, data)
