"""MTProto 2.0 key derivation helpers (msg_key and AES key/iv)."""
from .password import sha256


def mtproto2_key_iv(auth_key, msg_key, outgoing=True):
    """MTProto 2.0 KDF (Ls.getAesKeyIv)."""
    x = 0 if outgoing else 8
    a = sha256(msg_key, auth_key[x:x + 36])
    b = sha256(auth_key[40 + x:76 + x], msg_key)
    return a[:8] + b[8:24] + a[24:32], b[:8] + a[8:24] + b[24:32]


def mtproto2_msg_key(auth_key, plaintext, outgoing=True):
    x = 0 if outgoing else 8
    return sha256(auth_key[88 + x:120 + x], plaintext)[8:24]


