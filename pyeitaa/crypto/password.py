"""
Two step verification (SRP-2048) exactly as computed by the Eitaa web client:

    PH1 = SHA256(salt1 | password | salt1)
    PH2 = SHA256(salt2 | PH1 | salt2)
    x   = SHA256(salt2 | PBKDF2-HMAC-SHA512(PH2, salt1, 100000) | salt2)
"""
import hashlib
import os


def sha256(*parts):
    digest = hashlib.sha256()
    for part in parts:
        digest.update(part)
    return digest.digest()


def _b2i(data):
    return int.from_bytes(data, "big")


def _i2b(value, size=256):
    return value.to_bytes(size, "big")



def _ph2(password, salt1, salt2):
    pw = password.encode("utf-8") if isinstance(password, str) else password
    x = sha256(salt1, pw, salt1)
    x = sha256(salt2, x, salt2)
    x = hashlib.pbkdf2_hmac("sha512", x, salt1, 100000)
    return sha256(salt2, x, salt2)


def compute_check(password, account_password):
    """Return an inputCheckPasswordSRP dict for auth.checkPassword.

    `account_password` is the result of account.getPassword (dict/TLObject).
    """
    algo = account_password["current_algo"]
    if algo["_"] != "passwordKdfAlgoSHA256SHA256PBKDF2HMACSHA512iter100000SHA256ModPow":
        raise ValueError("Unsupported password algo: %s" % algo["_"])
    p_bytes, g = algo["p"], algo["g"]
    salt1, salt2 = algo["salt1"], algo["salt2"]
    p = _b2i(p_bytes)
    B_bytes = account_password["srp_B"]
    B = _b2i(B_bytes)
    if not (0 < B < p):
        raise ValueError("bad srp_B")

    x = _b2i(_ph2(password, salt1, salt2))
    g_b = _i2b(g)
    p_b = _i2b(p)
    k = _b2i(sha256(p_b, g_b))
    kg_x = (k * pow(g, x, p)) % p

    while True:
        a = _b2i(os.urandom(256))
        A = pow(g, a, p)
        if A.bit_length() < 1984 or (p - A).bit_length() < 1984:
            continue
        A_b = _i2b(A)
        u = _b2i(sha256(A_b, _i2b(B)))
        if u > 0:
            break

    g_b_minus = (B - kg_x) % p
    S = pow(g_b_minus, a + u * x, p)
    K = sha256(_i2b(S))
    h_p, h_g = sha256(p_b), sha256(g_b)
    M1 = sha256(bytes(x ^ y for x, y in zip(h_p, h_g)), sha256(salt1), sha256(salt2), A_b, _i2b(B), K)
    return {"_": "inputCheckPasswordSRP", "srp_id": account_password["srp_id"], "A": A_b, "M1": M1}


def compute_digest(password, new_algo):
    """v = g^x mod p, for account.updatePasswordSettings (new_password_hash)."""
    x = _b2i(_ph2(password, new_algo["salt1"], new_algo["salt2"]))
    return _i2b(pow(new_algo["g"], x, _b2i(new_algo["p"])))


