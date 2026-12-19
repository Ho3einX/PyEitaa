"""Device identifier ("imei") generation, same algorithm as the web client."""
import hashlib
import time

_ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyz"
_SUFFIX = "__web"
_LENGTH = 20


def base36(value):
    if value == 0:
        return "0"
    out = ""
    while value:
        value, rest = divmod(value, 36)
        out = _ALPHABET[rest] + out
    return out


def generate_imei(account_number=1, phone=None, now_ms=None):
    now_ms = int(time.time() * 1000) if now_ms is None else int(now_ms)
    account = base36(account_number)
    if phone is None:
        size = _LENGTH - len(account) - len(_SUFFIX)
        stamp = base36(now_ms)
        body = stamp[-size:]
        pad = (stamp * (size // max(len(stamp), 1) + 1))[:size - len(body)]
        return pad + body + account + _SUFFIX
    digits = "".join(ch for ch in str(phone) if ch.isdigit())
    if digits.startswith("00"):
        digits = digits[2:]
    stamp = base36(now_ms)[-8:].rjust(8, "0")
    size = _LENGTH - len(stamp) - len(account) - len(_SUFFIX)
    return hashlib.sha256(digits.encode()).hexdigest()[:size] + stamp + account + _SUFFIX
