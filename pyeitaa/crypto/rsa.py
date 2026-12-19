"""
RSA public keys used during the MTProto key exchange, and the two padding
schemes servers accept for p_q_inner_data.

The keys were read from the official Android client (libtmessages).
"""
import base64
import hashlib
import os

from .aes import aes_ige_encrypt

SERVER_KEYS = (
    """-----BEGIN RSA PUBLIC KEY-----
MIIBCgKCAQEAyr+18Rex2ohtVy8sroGPBwXD3DOoKCSpjDqYoXgCqB7ioln4eDCF
fOBUlfXUEvM/fnKCpF46VkAftlb4VuPDeQSS/ZxZYEGqHaywlroVnXHIjgqoxiAd
192xRGreuXIaUKmkwlM9JID9WS2jUsTpzQ91L8MEPLJ/4zrBwZua8W5fECwCCh2c
9G5IzzBm+otMS/YKwmR1olzRCyEkyAEjXWqBI9Ftv5eG8m0VkBzOG655WIYdyV0H
fDK/NWcvGqa0w/nriMD6mDjKOryamw0OP9QuYgMN0C9xMW9y8SmP4h92OAWodTYg
Y1hZCxdv6cs5UnW9+PWvS+WIbkh+GaWYxwIDAQAB
-----END RSA PUBLIC KEY-----""",
    """-----BEGIN RSA PUBLIC KEY-----
MIIBCgKCAQEAyMEdY1aR+sCR3ZSJrtztKTKqigvO/vBfqACJLZtS7QMgCGXJ6XIR
yy7mx66W0/sOFa7/1mAZtEoIokDP3ShoqF4fVNb6XeqgQfaUHd8wJpDWHcR2OFwv
plUUI1PLTktZ9uW2WE23b+ixNwJjJGwBDJPQEQFBE+vfmH0JP503wr5INS1poWg/
j25sIWeYPHYeOrFp/eXaqhISP6G+q2IeTaWTXpwZj4LzXq5YOpk4bYEQ6mvRq7D1
aHWfYmlEGepfaYR8Q0YqvvhYtMte3ITnuSJs171+GDqpdKcSwHnd6FudwGO4pcCO
j4WcDuXc2CTHgH8gFTNhp/Y8/SpDOhvn9QIDAQAB
-----END RSA PUBLIC KEY-----""",
    """-----BEGIN RSA PUBLIC KEY-----
MIIBCgKCAQEA6LszBcC1LGzyr992NzE0ieY+BSaOW622Aa9Bd4ZHLl+TuFQ4lo4g
5nKaMBwK/BIb9xUfg0Q29/2mgIR6Zr9krM7HjuIcCzFvDtr+L0GQjae9H0pRB2OO
62cECs5HKhT5DZ98K33vmWiLowc621dQuwKWSQKjWf50XYFw42h21P2KXUGyp2y/
+aEyZ+uVgLLQbRA1dEjSDZ2iGRy12Mk5gpYc397aYp438fsJoHIgJ2lgMv5h7WY9
t6N/byY9Nw9p21Og3AoXSL2q/2IJ1WRUhebgAdGVMlV1fkuOQoEzR7EdpqtQD9Cs
5+bfo3Nhmcyvk5ftB0WkJ9z6bNZ7yxrP8wIDAQAB
-----END RSA PUBLIC KEY-----""",
)


def _read_length(data, pos):
    length = data[pos]
    pos += 1
    if length & 0x80:
        count = length & 0x7F
        length = int.from_bytes(data[pos:pos + count], "big")
        pos += count
    return length, pos


def parse_pkcs1_pem(pem):
    """Returns (n, e) from a PEM "RSA PUBLIC KEY" block (PKCS1, two DER integers)."""
    lines = [l for l in pem.strip().splitlines() if not l.startswith("-----")]
    der = base64.b64decode("".join(lines))
    if der[0] != 0x30:
        raise ValueError("Not a DER sequence")
    _length, pos = _read_length(der, 1)
    values = []
    for _ in range(2):
        if der[pos] != 0x02:
            raise ValueError("Expected a DER integer")
        length, pos = _read_length(der, pos + 1)
        values.append(int.from_bytes(der[pos:pos + length], "big"))
        pos += length
    return values[0], values[1]


def _tl_bytes(data):
    length = len(data)
    if length < 254:
        out = bytes((length,)) + data
        padding = (length + 1) % 4
    else:
        out = b"\xfe" + length.to_bytes(3, "little") + data
        padding = length % 4
    return out + bytes((4 - padding) % 4)


class PublicKey:
    def __init__(self, pem):
        self.n, self.e = parse_pkcs1_pem(pem)
        n_bytes = self.n.to_bytes((self.n.bit_length() + 7) // 8, "big")
        e_bytes = self.e.to_bytes((self.e.bit_length() + 7) // 8, "big")
        digest = hashlib.sha1(_tl_bytes(n_bytes) + _tl_bytes(e_bytes)).digest()
        self.fingerprint = int.from_bytes(digest[-8:], "little", signed=True)

    def raw_encrypt(self, data):
        return pow(int.from_bytes(data, "big"), self.e, self.n).to_bytes(256, "big")

    def encrypt_legacy(self, data):
        """sha1(data) + data + random padding up to 255 bytes, then raw RSA."""
        if len(data) > 235:
            raise ValueError("Inner data too large")
        payload = hashlib.sha1(data).digest() + data
        payload += os.urandom(255 - len(payload))
        return self.raw_encrypt(payload)

    def encrypt_rsa_pad(self, data):
        """RSA_PAD scheme (AES-IGE wrapped, retried until the value is below n)."""
        if len(data) > 144:
            raise ValueError("Inner data too large")
        padded = data + os.urandom(192 - len(data))
        reversed_data = padded[::-1]
        while True:
            temp_key = os.urandom(32)
            with_hash = reversed_data + hashlib.sha256(temp_key + padded).digest()
            encrypted = aes_ige_encrypt(with_hash, temp_key, bytes(32))
            key_xor = bytes(a ^ b for a, b in zip(temp_key, hashlib.sha256(encrypted).digest()))
            candidate = key_xor + encrypted
            if int.from_bytes(candidate, "big") < self.n:
                return self.raw_encrypt(candidate)


def load_keys(extra_pems=()):
    keys = {}
    for pem in tuple(SERVER_KEYS) + tuple(extra_pems):
        key = PublicKey(pem)
        keys[key.fingerprint] = key
    return keys
