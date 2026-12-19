"""
Pure Python AES-256 with IGE mode, used by the MTProto 2.0 helpers.
It has no dependencies, so it is slow; it is only needed for the encrypted transport mode.
"""



_SBOX = None


def _init_aes():
    global _SBOX, _INV, _RCON
    sbox = [0] * 256
    p = q = 1
    while True:
        p = p ^ ((p << 1) & 0xFF) ^ (0x1B if p & 0x80 else 0)
        q ^= q << 1; q ^= q << 2; q ^= q << 4; q &= 0xFF
        if q & 0x80:
            q ^= 0x09
        x = q ^ ((q << 1 | q >> 7) & 0xFF) ^ ((q << 2 | q >> 6) & 0xFF) ^ ((q << 3 | q >> 5) & 0xFF) ^ ((q << 4 | q >> 4) & 0xFF)
        sbox[p] = x ^ 0x63
        if p == 1:
            break
    sbox[0] = 0x63
    _SBOX = sbox
    _INV = [0] * 256
    for i, v in enumerate(sbox):
        _INV[v] = i
    _RCON = [1, 2, 4, 8, 16, 32, 64, 128, 27, 54]


def _xt(a):
    return ((a << 1) ^ 0x1B) & 0xFF if a & 0x80 else a << 1


def _mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a = _xt(a)
        b >>= 1
    return r


class AES256:
    def __init__(self, key):
        if _SBOX is None:
            _init_aes()
        w = [list(key[i:i + 4]) for i in range(0, 32, 4)]
        for i in range(8, 60):
            t = list(w[i - 1])
            if i % 8 == 0:
                t = [_SBOX[b] for b in t[1:] + t[:1]]
                t[0] ^= _RCON[i // 8 - 1]
            elif i % 8 == 4:
                t = [_SBOX[b] for b in t]
            w.append([a ^ b for a, b in zip(w[i - 8], t)])
        self.rk = [sum(w[r * 4:r * 4 + 4], []) for r in range(15)]

    def encrypt(self, block):
        s = [a ^ b for a, b in zip(block, self.rk[0])]
        for r in range(1, 15):
            s = [_SBOX[b] for b in s]
            s = [s[(i + 4 * (i % 4)) % 16] for i in range(16)]
            if r != 14:
                s = sum(([_mul(c[0], 2) ^ _mul(c[1], 3) ^ c[2] ^ c[3], c[0] ^ _mul(c[1], 2) ^ _mul(c[2], 3) ^ c[3],
                          c[0] ^ c[1] ^ _mul(c[2], 2) ^ _mul(c[3], 3), _mul(c[0], 3) ^ c[1] ^ c[2] ^ _mul(c[3], 2)]
                         for c in (s[i:i + 4] for i in range(0, 16, 4))), [])
            s = [a ^ b for a, b in zip(s, self.rk[r])]
        return bytes(s)

    def decrypt(self, block):
        s = [a ^ b for a, b in zip(block, self.rk[14])]
        for r in range(13, -1, -1):
            s = [s[(i - 4 * (i % 4)) % 16] for i in range(16)]
            s = [_INV[b] for b in s]
            s = [a ^ b for a, b in zip(s, self.rk[r])]
            if r:
                s = sum(([_mul(c[0], 14) ^ _mul(c[1], 11) ^ _mul(c[2], 13) ^ _mul(c[3], 9),
                          _mul(c[0], 9) ^ _mul(c[1], 14) ^ _mul(c[2], 11) ^ _mul(c[3], 13),
                          _mul(c[0], 13) ^ _mul(c[1], 9) ^ _mul(c[2], 14) ^ _mul(c[3], 11),
                          _mul(c[0], 11) ^ _mul(c[1], 13) ^ _mul(c[2], 9) ^ _mul(c[3], 14)]
                         for c in (s[i:i + 4] for i in range(0, 16, 4))), [])
        return bytes(s)


def aes_ige_encrypt(data, key, iv):
    aes = AES256(key)
    x, y = iv[:16], iv[16:]
    out = bytearray()
    for i in range(0, len(data), 16):
        blk = data[i:i + 16]
        c = bytes(a ^ b for a, b in zip(aes.encrypt(bytes(a ^ b for a, b in zip(blk, x))), y))
        out += c
        x, y = c, blk
    return bytes(out)


def aes_ige_decrypt(data, key, iv):
    aes = AES256(key)
    x, y = iv[:16], iv[16:]
    out = bytearray()
    for i in range(0, len(data), 16):
        blk = data[i:i + 16]
        p = bytes(a ^ b for a, b in zip(aes.decrypt(bytes(a ^ b for a, b in zip(blk, y))), x))
        out += p
        x, y = blk, p
    return bytes(out)


