from enum import Enum

from numpy import meshgrid

# data global byte size
BIT_SIZE_CODE = 8
BIT_SIZE_PORT = 16
BIT_SIZE_SECRET_ID = 8
BIT_SIZE_NONCE = 16


class Codes(Enum):
    EXCHANGE_REQUEST = 32
    EXCHANGE_RESPONSE = 132
    DECRYPT_AND_RETURN_REQUEST = 1
    DECRYPT_AND_RETURN_RESPONSE = 101
    DECRYPT_AND_FORWARD_REQUEST = 50
    DECRYPT_AND_FORWARD_RESPONSE = 150


class Message:
    def __init__(self, code: Codes, *args, msg="", emsg=b"") -> None:
        if type(msg) != str:
            msg = str(msg)
        self.code: Codes = code
        self.message: str = msg
        self.emessage: bytes = emsg
        self.args = args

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
    return (_header_converter(msg) + format(msg.args[0], 'b').zfill(BIT_SIZE_SECRET_ID) + msg.message).encode()


def _decrypt_and_return_request_ser(msg: Message) -> bytes:
    return (_header_converter(msg) + format(msg.args[0], 'b').zfill(BIT_SIZE_SECRET_ID)).encode() + msg.args[1] + msg.emessage


def _decrypt_and_return_response_ser(msg: Message) -> bytes:
    return (_header_converter(msg) + msg.message).encode()


""" ---------- des functions ---------- """


def _exchange_request_des(code: Codes, data: bytes) -> Message:
    data = data.decode()
    return Message(code, msg=data[BIT_SIZE_CODE:])


def _exchange_response_des(code: Codes, data: bytes) -> Message:
    data = data.decode()
    return Message(code, int(data[BIT_SIZE_CODE:BIT_SIZE_CODE + BIT_SIZE_SECRET_ID], 2), msg=data[BIT_SIZE_CODE + BIT_SIZE_SECRET_ID:])


def _decrypt_and_return_request_des(code: Codes, data: bytes) -> Message:
    return Message(code, int(data[BIT_SIZE_CODE: BIT_SIZE_CODE + BIT_SIZE_SECRET_ID].decode(), 2),
        data[BIT_SIZE_CODE + BIT_SIZE_SECRET_ID: BIT_SIZE_CODE + BIT_SIZE_SECRET_ID + BIT_SIZE_NONCE],
        emsg=data[BIT_SIZE_CODE + BIT_SIZE_SECRET_ID + BIT_SIZE_NONCE:])


def _decrypt_and_return_response_des(code: Codes, data: bytes) -> Message:
    data = data.decode()
    return Message(code, msg=data[BIT_SIZE_CODE:])


# functions dictionaries
_ser_funcs = {
    Codes.EXCHANGE_REQUEST: _exchange_request_ser,
    Codes.EXCHANGE_RESPONSE: _exchange_response_ser,
    Codes.DECRYPT_AND_RETURN_REQUEST: _decrypt_and_return_request_ser,
    Codes.DECRYPT_AND_RETURN_RESPONSE: _decrypt_and_return_response_ser
}

_des_funcs = {
    Codes.EXCHANGE_REQUEST: _exchange_request_des,
    Codes.EXCHANGE_RESPONSE: _exchange_response_des,
    Codes.DECRYPT_AND_RETURN_REQUEST: _decrypt_and_return_request_des,
    Codes.DECRYPT_AND_RETURN_RESPONSE: _decrypt_and_return_response_des
}


""" ---------- main functions ---------- """


def serialize(msg: Message) -> bytes:
    return _ser_funcs[msg.code](msg)


def deserialize(data: bytes) -> Message:
    code = Codes(int(data[:BIT_SIZE_CODE], 2))
    return _des_funcs[code](code, data)
