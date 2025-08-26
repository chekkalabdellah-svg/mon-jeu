import struct

class RubyMarshalError(Exception):
    pass

def __read_str(f, n):
    s = f.read(n)
    if len(s) < n:
        raise RubyMarshalError("Unexpected end of file")
    return s

def __read_int(f):
    b = ord(f.read(1))
    if b == 0: return 0
    if b > 0: return int.from_bytes(f.read(b), "little", signed=True)
    if b < 0: return -int.from_bytes(f.read(-b), "little", signed=True)
    return b

def load_rxdata(filepath):
    with open(filepath, "rb") as f:
        if f.read(2) != b'\x04\x08':
            raise RubyMarshalError("Not a Ruby Marshal file")
        return __read_obj(f)

def __read_obj(f):
    type_byte = f.read(1)
    if not type_byte:
        raise RubyMarshalError("Unexpected EOF")
    t = type_byte[0]
    if t == 0x69:  # 'i' Integer
        return __read_int(f)
    elif t == 0x22:  # '"' String
        l = __read_int(f)
        return __read_str(f, l)
    elif t == 0x5B:  # '[' Array
        l = __read_int(f)
        return [__read_obj(f) for _ in range(l)]
    elif t == 0x7B:  # '{' Hash
        l = __read_int(f)
        return {__read_obj(f): __read_obj(f) for _ in range(l)}
    elif t == 0x30:  # '0' Nil
        return None
    elif t == 0x54:  # 'T' True
        return True
    elif t == 0x46:  # 'F' False
        return False
    elif t == 0x3A:  # ':' Symbol
        l = __read_int(f)
        return __read_str(f, l).decode("utf-8")
    elif t in [0x63, 0x75, 0x6F]:  # 'c', 'u', 'o' user class/struct
        name = __read_obj(f)
        content = __read_obj(f)
        return {"__class__": name, "data": content}
    else:
        return None