"""
Runtime base classes for every generated TL type and request.

Each generated class only declares metadata:

    CONSTRUCTOR_ID   unsigned 32 bit constructor id
    QUALNAME         TL name, e.g. "messages.sendMessage"
    _PARAMS          tuple of (python_name, tl_name, tl_type)
    _RESULT          TL result type of a request

Serialization and deserialization are driven by that metadata, so the
generated modules stay small and readable.
"""
import base64
import datetime
import json
import re
import struct
import zlib

FLAGS_MARK = chr(35)
VECTOR_ID = 0x1CB5C415
GZIP_ID = 0x3072CFA1
BOOL_TRUE = 0x997275B5
BOOL_FALSE = 0xBC799737

_FLAG_RE = re.compile(r"^(\w+)\.(\d+)\?(.+)$")
_PRIMITIVES = {"int", "long", "double", "string", "bytes", "int128", "int256", "Bool", "true"}

_by_id = {}


def register(cls):
    _by_id[cls.CONSTRUCTOR_ID] = cls
    return cls


def class_for_id(constructor_id):
    return _by_id.get(constructor_id)


class BinaryWriter:
    __slots__ = ("_buf",)

    def __init__(self):
        self._buf = bytearray()

    def write_int(self, value):
        self._buf += struct.pack("<I", int(value) & 0xFFFFFFFF)

    def write_long(self, value):
        self._buf += struct.pack("<Q", int(value) & 0xFFFFFFFFFFFFFFFF)

    def write_double(self, value):
        self._buf += struct.pack("<d", float(value))

    def write_raw(self, data):
        self._buf += data

    def write_bytes(self, data):
        if isinstance(data, str):
            data = data.encode("utf-8")
        data = bytes(data or b"")
        length = len(data)
        if length < 254:
            self._buf += bytes((length,)) + data
            padding = (length + 1) % 4
        else:
            self._buf += b"\xfe" + struct.pack("<I", length)[:3] + data
            padding = length % 4
        if padding:
            self._buf += bytes(4 - padding)

    def get_bytes(self):
        return bytes(self._buf)


class BinaryReader:
    __slots__ = ("_data", "_pos")

    def __init__(self, data):
        self._data = memoryview(data)
        self._pos = 0

    def _take(self, count):
        end = self._pos + count
        if end > len(self._data):
            raise EOFError("Unexpected end of TL data")
        chunk = bytes(self._data[self._pos:end])
        self._pos = end
        return chunk

    def read_int(self, signed=True):
        return struct.unpack("<i" if signed else "<I", self._take(4))[0]

    def read_long(self):
        return struct.unpack("<q", self._take(8))[0]

    def read_double(self):
        return struct.unpack("<d", self._take(8))[0]

    def read_raw(self, count):
        return self._take(count)

    def read_bytes(self):
        first = self._take(1)[0]
        if first == 254:
            length = struct.unpack("<I", self._take(3) + b"\x00")[0]
            padding = length % 4
        else:
            length = first
            padding = (length + 1) % 4
        data = self._take(length)
        if padding:
            self._take(4 - padding)
        return data

    def read_string(self):
        return self.read_bytes().decode("utf-8", errors="replace")

    def remaining(self):
        return len(self._data) - self._pos

    def read_object(self, expected=None):
        constructor_id = self.read_int(signed=False)
        if constructor_id == GZIP_ID:
            return BinaryReader(zlib.decompress(self.read_bytes(), 47)).read_object(expected)
        if constructor_id == BOOL_TRUE:
            return True
        if constructor_id == BOOL_FALSE:
            return False
        if constructor_id == VECTOR_ID:
            count = self.read_int()
            inner = expected[7:-1] if expected and expected.startswith("Vector<") else None
            if inner in _PRIMITIVES:
                return [_read_value(self, inner) for _ in range(count)]
            if inner is None and count and self.remaining() == count * 8:
                return [self.read_long() for _ in range(count)]
            return [self.read_object(inner) for _ in range(count)]
        cls = _by_id.get(constructor_id)
        if cls is None:
            from ..errors import TypeNotFoundError
            raise TypeNotFoundError(constructor_id, self.remaining())
        return cls._read_body(self)


def _write_value(writer, tl_type, value):
    if tl_type in ("int", FLAGS_MARK):
        writer.write_int(value or 0)
    elif tl_type == "long":
        writer.write_long(value or 0)
    elif tl_type == "double":
        writer.write_double(value or 0)
    elif tl_type in ("int128", "int256"):
        size = 16 if tl_type == "int128" else 32
        if isinstance(value, int):
            value = value.to_bytes(size, "little", signed=value < 0)
        writer.write_raw(bytes(value))
    elif tl_type in ("string", "bytes"):
        writer.write_bytes(value if value is not None else b"")
    elif tl_type == "Bool":
        writer.write_int(BOOL_TRUE if value else BOOL_FALSE)
    elif tl_type == "true":
        return
    elif tl_type.startswith("Vector<") or tl_type.startswith("vector<"):
        if tl_type[0] == "V":
            writer.write_int(VECTOR_ID)
        items = list(value or ())
        writer.write_int(len(items))
        for item in items:
            _write_value(writer, tl_type[7:-1], item)
    elif isinstance(value, (bytes, bytearray)):
        writer.write_raw(bytes(value))
    elif isinstance(value, TLObject):
        writer.write_raw(value._bytes())
    elif isinstance(value, dict):
        writer.write_raw(TLObject.from_dict(value)._bytes())
    elif value is None:
        raise TypeError("A value of type %s is required but None was given" % tl_type)
    else:
        raise TypeError("Cannot serialize %r as %s" % (value, tl_type))


def _read_value(reader, tl_type):
    if tl_type in ("int", FLAGS_MARK):
        return reader.read_int()
    if tl_type == "long":
        return reader.read_long()
    if tl_type == "double":
        return reader.read_double()
    if tl_type == "int128":
        return reader.read_raw(16)
    if tl_type == "int256":
        return reader.read_raw(32)
    if tl_type == "string":
        return reader.read_string()
    if tl_type == "bytes":
        return reader.read_bytes()
    if tl_type == "true":
        return True
    if tl_type == "Bool":
        return reader.read_int(signed=False) == BOOL_TRUE
    if tl_type.startswith("Vector<") or tl_type.startswith("vector<"):
        if tl_type[0] == "V":
            constructor_id = reader.read_int(signed=False)
            if constructor_id == GZIP_ID:
                return _read_value(BinaryReader(zlib.decompress(reader.read_bytes(), 47)), tl_type)
        count = reader.read_int()
        return [_read_value(reader, tl_type[7:-1]) for _ in range(count)]
    return reader.read_object(tl_type)


class TLObject:
    CONSTRUCTOR_ID = None
    QUALNAME = None
    _PARAMS = ()

    def __init__(self, **kwargs):
        for py_name, _tl_name, tl_type in self._PARAMS:
            if tl_type == FLAGS_MARK:
                continue
            setattr(self, py_name, kwargs.get(py_name))

    def _flags(self):
        values = {}
        for py_name, _tl_name, tl_type in self._PARAMS:
            if tl_type == FLAGS_MARK:
                values[py_name] = 0
        for py_name, _tl_name, tl_type in self._PARAMS:
            match = _FLAG_RE.match(tl_type)
            if not match:
                continue
            value = getattr(self, py_name, None)
            present = bool(value) if match.group(3) == "true" else value is not None
            if present:
                values[match.group(1)] = values.get(match.group(1), 0) | (1 << int(match.group(2)))
        return values

    def _bytes(self):
        writer = BinaryWriter()
        writer.write_int(self.CONSTRUCTOR_ID)
        flags = self._flags()
        for py_name, _tl_name, tl_type in self._PARAMS:
            if tl_type == FLAGS_MARK:
                writer.write_int(flags.get(py_name, 0))
                continue
            match = _FLAG_RE.match(tl_type)
            if match:
                if not flags.get(match.group(1), 0) >> int(match.group(2)) & 1:
                    continue
                tl_type = match.group(3)
            _write_value(writer, tl_type, getattr(self, py_name, None))
        return writer.get_bytes()

    def __bytes__(self):
        return self._bytes()

    @classmethod
    def _read_body(cls, reader):
        obj = cls.__new__(cls)
        flags = {}
        for py_name, _tl_name, tl_type in cls._PARAMS:
            if tl_type == FLAGS_MARK:
                flags[py_name] = reader.read_int(signed=False)
                continue
            match = _FLAG_RE.match(tl_type)
            if match:
                if not flags.get(match.group(1), 0) >> int(match.group(2)) & 1:
                    setattr(obj, py_name, False if match.group(3) == "true" else None)
                    continue
                tl_type = match.group(3)
            setattr(obj, py_name, _read_value(reader, tl_type))
        return obj

    @classmethod
    def from_reader(cls, reader):
        return cls._read_body(reader)

    @staticmethod
    def from_bytes(data, expected=None):
        return BinaryReader(data).read_object(expected)

    @staticmethod
    def from_dict(data):
        from . import alltlobjects
        name = data["_"]
        cls = alltlobjects.by_qualname(name)
        if cls is None:
            raise KeyError("Unknown TL name: %s" % name)
        kwargs = {}
        for py_name, tl_name, tl_type in cls._PARAMS:
            if tl_type == FLAGS_MARK:
                continue
            if tl_name in data:
                kwargs[py_name] = data[tl_name]
            elif py_name in data:
                kwargs[py_name] = data[py_name]
        return cls(**kwargs)

    def to_dict(self):
        result = {"_": self.__class__.__name__}
        for py_name, _tl_name, tl_type in self._PARAMS:
            if tl_type == FLAGS_MARK:
                continue
            result[py_name] = _to_plain(getattr(self, py_name, None))
        return result

    def to_json(self, **kwargs):
        return json.dumps(self.to_dict(), default=_json_default, ensure_ascii=False, **kwargs)

    def stringify(self):
        return pretty_format(self, indent=0)

    def __eq__(self, other):
        return isinstance(other, TLObject) and type(self) is type(other) and self.to_dict() == other.to_dict()

    def __hash__(self):
        return id(self)

    def __repr__(self):
        return pretty_format(self)

    __str__ = __repr__


class TLRequest(TLObject):
    _RESULT = None

    @staticmethod
    def read_result(reader, expected=None):
        return reader.read_object(expected)

    async def resolve(self, client, utils):
        return None


def _to_plain(value):
    if isinstance(value, TLObject):
        return value.to_dict()
    if isinstance(value, list):
        return [_to_plain(v) for v in value]
    return value


def _json_default(value):
    if isinstance(value, (bytes, bytearray)):
        return base64.b64encode(value).decode()
    if isinstance(value, datetime.datetime):
        return value.isoformat()
    return repr(value)


def pretty_format(obj, indent=None):
    if indent is None:
        if isinstance(obj, TLObject):
            return "%s(%s)" % (obj.__class__.__name__, ", ".join(
                "%s=%s" % (k, pretty_format(v)) for k, v in obj.to_dict().items() if k != "_"))
        if isinstance(obj, dict):
            if "_" in obj:
                return "%s(%s)" % (obj["_"], ", ".join(
                    "%s=%s" % (k, pretty_format(v)) for k, v in obj.items() if k != "_"))
            return "{%s}" % ", ".join("%s: %s" % (k, pretty_format(v)) for k, v in obj.items())
        if isinstance(obj, list):
            return "[%s]" % ", ".join(pretty_format(v) for v in obj)
        return repr(obj)
    pad = "\t" * indent
    if isinstance(obj, TLObject):
        obj = obj.to_dict()
    if isinstance(obj, dict):
        head = obj.get("_", "")
        body = ",\n".join("%s\t%s=%s" % (pad, k, pretty_format(v, indent + 1)) for k, v in obj.items() if k != "_")
        return "%s(\n%s\n%s)" % (head, body, pad) if body else "%s()" % head
    if isinstance(obj, list):
        if not obj:
            return "[]"
        return "[\n%s\n%s]" % (",\n".join("%s\t%s" % (pad, pretty_format(v, indent + 1)) for v in obj), pad)
    return repr(obj)
