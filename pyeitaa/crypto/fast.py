"""
AES-IGE and AES-CTR with optional native acceleration.

Uses tgcrypto when installed, then the cryptography package, and falls back to
the pure Python implementation otherwise.
"""
from . import aes as _pure

try:
    import tgcrypto as _tg
except ImportError:
    _tg = None

try:
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
except ImportError:
    Cipher = None

BACKEND = "tgcrypto" if _tg else ("cryptography" if Cipher else "python")


def _xor(a, b):
    return (int.from_bytes(a, "big") ^ int.from_bytes(b, "big")).to_bytes(len(a), "big")


def ige_encrypt(data, key, iv):
    if _tg:
        return _tg.ige256_encrypt(data, key, iv)
    if Cipher:
        encryptor = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
        x, y = iv[:16], iv[16:]
        out = bytearray()
        for i in range(0, len(data), 16):
            block = data[i:i + 16]
            cipher_block = _xor(encryptor.update(_xor(block, x)), y)
            out += cipher_block
            x, y = cipher_block, block
        return bytes(out)
    return _pure.aes_ige_encrypt(data, key, iv)


def ige_decrypt(data, key, iv):
    if _tg:
        return _tg.ige256_decrypt(data, key, iv)
    if Cipher:
        decryptor = Cipher(algorithms.AES(key), modes.ECB()).decryptor()
        x, y = iv[:16], iv[16:]
        out = bytearray()
        for i in range(0, len(data), 16):
            block = data[i:i + 16]
            plain = _xor(decryptor.update(_xor(block, y)), x)
            out += plain
            x, y = block, plain
        return bytes(out)
    return _pure.aes_ige_decrypt(data, key, iv)


class CTR:
    """Stateful AES-256-CTR stream, as used by the obfuscated transport."""

    def __init__(self, key, iv):
        self.key = key
        self.iv = bytearray(iv)
        self.state = bytearray(1)
        if _tg:
            self._mode = "tg"
        elif Cipher:
            self._mode = "c"
            self._ctx = Cipher(algorithms.AES(key), modes.CTR(bytes(iv))).encryptor()
        else:
            self._mode = "py"
            self._aes = _pure.AES256(key)
            self._counter = int.from_bytes(iv, "big")
            self._stream = b""

    def __call__(self, data):
        if self._mode == "tg":
            return _tg.ctr256_encrypt(data, self.key, self.iv, self.state)
        if self._mode == "c":
            return self._ctx.update(data)
        out = bytearray()
        for byte in data:
            if not self._stream:
                self._stream = self._aes.encrypt(self._counter.to_bytes(16, "big"))
                self._counter = (self._counter + 1) % (1 << 128)
            out.append(byte ^ self._stream[0])
            self._stream = self._stream[1:]
        return bytes(out)
