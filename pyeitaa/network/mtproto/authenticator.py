"""
Creates a permanent auth key with the server (Diffie-Hellman over RSA).

Steps: req_pq_multi -> factorize pq -> req_DH_params (RSA encrypted inner data)
-> decrypt server_DH_inner_data -> set_client_DH_params -> dh_gen_ok.
"""
import hashlib
import os
import struct
import time

from ...crypto.factor import factorize
from ...crypto.fast import ige_decrypt, ige_encrypt
from ...crypto.rsa import load_keys
from ...errors import AuthKeyNotFound, TransportError
from ...tl.tlobject import BinaryReader
from ...tl import functions, types

DH_SAFE_BITS = 2048


def _sha1(*parts):
    return hashlib.sha1(b"".join(parts)).digest()


def _int_to_bytes(value):
    return value.to_bytes((value.bit_length() + 7) // 8, "big")


class AuthKey:
    def __init__(self, key):
        self.key = key
        digest = hashlib.sha1(key).digest()
        self.key_id = digest[-8:]
        self.aux_hash = digest[:8]

    def calc_new_nonce_hash(self, new_nonce, number):
        return _sha1(new_nonce, bytes((number,)), self.aux_hash)[4:20]


class PlainSender:
    """Unencrypted messages, only used during the key exchange."""

    def __init__(self, transport, time_offset=0):
        self.transport = transport
        self.time_offset = time_offset
        self._last = 0

    def _msg_id(self):
        now = time.time() + self.time_offset
        msg_id = (int(now) << 32) | (int((now % 1) * 2 ** 30) << 2)
        if msg_id <= self._last:
            msg_id = self._last + 4
        self._last = msg_id
        return msg_id

    async def send(self, request):
        body = bytes(request)
        await self.transport.send(bytes(8) + struct.pack("<qi", self._msg_id(), len(body)) + body)
        data = await self.transport.recv()
        reader = BinaryReader(data)
        if reader.read_long() != 0:
            raise TransportError("Expected an unencrypted answer")
        reader.read_long()
        length = reader.read_int()
        return BinaryReader(reader.read_raw(length)).read_object()


async def do_authentication(transport, dc_id=1, rsa_pad=False, extra_keys=()):
    """Returns (AuthKey, time_offset, first_server_salt)."""
    keys = load_keys(extra_keys)
    sender = PlainSender(transport)
    nonce = os.urandom(16)
    res_pq = await sender.send(functions.ReqPqMultiRequest(nonce=nonce))
    if not isinstance(res_pq, types.ResPQ) or res_pq.nonce != nonce:
        raise AuthKeyNotFound("Invalid resPQ answer")
    pq = int.from_bytes(res_pq.pq, "big")
    p, q = factorize(pq)
    p_bytes, q_bytes = _int_to_bytes(p), _int_to_bytes(q)
    new_nonce = os.urandom(32)
    inner = bytes(types.PQInnerDataDc(pq=res_pq.pq, p=p_bytes, q=q_bytes, nonce=nonce,
                                      server_nonce=res_pq.server_nonce, new_nonce=new_nonce, dc=dc_id))
    key = None
    for fingerprint in res_pq.server_public_key_fingerprints:
        key = keys.get(fingerprint)
        if key is not None:
            break
    if key is None:
        raise AuthKeyNotFound("None of the server fingerprints %s matches a known RSA key"
                              % [hex(f & 0xFFFFFFFFFFFFFFFF) for f in res_pq.server_public_key_fingerprints])
    encrypted = key.encrypt_rsa_pad(inner) if rsa_pad else key.encrypt_legacy(inner)
    dh_params = await sender.send(functions.ReqDHParamsRequest(
        nonce=nonce, server_nonce=res_pq.server_nonce, p=p_bytes, q=q_bytes,
        public_key_fingerprint=key.fingerprint, encrypted_data=encrypted))
    if not isinstance(dh_params, types.ServerDHParamsOk):
        raise AuthKeyNotFound("Server refused the DH parameters: %s" % type(dh_params).__name__)

    server_nonce = res_pq.server_nonce
    tmp_key = _sha1(new_nonce, server_nonce) + _sha1(server_nonce, new_nonce)[:12]
    tmp_iv = _sha1(server_nonce, new_nonce)[12:] + _sha1(new_nonce, new_nonce) + new_nonce[:4]
    plain = ige_decrypt(dh_params.encrypted_answer, tmp_key, tmp_iv)
    inner_reader = BinaryReader(plain[20:])
    dh_inner = inner_reader.read_object()
    if _sha1(plain[20:20 + inner_reader._pos]) != plain[:20]:
        raise AuthKeyNotFound("DH inner data hash mismatch")
    if dh_inner.nonce != nonce or dh_inner.server_nonce != server_nonce:
        raise AuthKeyNotFound("Invalid nonce in DH inner data")
    dh_prime = int.from_bytes(dh_inner.dh_prime, "big")
    g = dh_inner.g
    g_a = int.from_bytes(dh_inner.g_a, "big")
    if dh_prime.bit_length() != DH_SAFE_BITS or not (1 < g_a < dh_prime - 1):
        raise AuthKeyNotFound("Unsafe DH parameters")
    time_offset = dh_inner.server_time - int(time.time())

    retry_id = 0
    while True:
        b = int.from_bytes(os.urandom(256), "big")
        g_b = pow(g, b, dh_prime)
        safety = 2 ** (DH_SAFE_BITS - 64)
        if not (safety < g_b < dh_prime - safety and safety < g_a < dh_prime - safety):
            continue
        client_inner = bytes(types.ClientDHInnerData(nonce=nonce, server_nonce=server_nonce,
                                                     retry_id=retry_id, g_b=_int_to_bytes(g_b)))
        with_hash = _sha1(client_inner) + client_inner
        with_hash += os.urandom((16 - len(with_hash) % 16) % 16)
        answer = await sender.send(functions.SetClientDHParamsRequest(
            nonce=nonce, server_nonce=server_nonce, encrypted_data=ige_encrypt(with_hash, tmp_key, tmp_iv)))
        auth_key = AuthKey(pow(g_a, b, dh_prime).to_bytes(256, "big"))
        if isinstance(answer, types.DhGenOk):
            if answer.new_nonce_hash1 != auth_key.calc_new_nonce_hash(new_nonce, 1):
                raise AuthKeyNotFound("Invalid new_nonce_hash1")
            salt = struct.unpack("<q", bytes(a ^ b for a, b in zip(new_nonce[:8], server_nonce[:8])))[0]
            return auth_key, time_offset, salt
        if isinstance(answer, types.DhGenRetry):
            retry_id = int.from_bytes(auth_key.aux_hash, "little", signed=True)
            continue
        raise AuthKeyNotFound("Key exchange failed: %s" % type(answer).__name__)
