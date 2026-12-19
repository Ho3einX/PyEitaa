"""Offline tests for the TCP / MTProto 2.0 layer."""
import asyncio
import hashlib
import os
import struct
import unittest

from pyeitaa.crypto.factor import factorize
from pyeitaa.crypto.fast import CTR, ige_decrypt, ige_encrypt
from pyeitaa.crypto.rsa import load_keys
from pyeitaa.network.mtproto import AuthKey, MTProtoSender, MTProtoState, ObfuscatedTransport
from pyeitaa.sessions import MemorySession
from pyeitaa.tl import functions, types


def server_encrypt(state, msg_id, seq_no, body):
    plain = struct.pack("<q", state.salt) + state.session_id + struct.pack("<qii", msg_id, seq_no, len(body)) + body
    plain += os.urandom(16 - len(plain) % 16 + 16)
    key = state.auth_key.key
    msg_key = hashlib.sha256(key[96:128] + plain).digest()[8:24]
    a = hashlib.sha256(msg_key + key[8:44]).digest()
    b = hashlib.sha256(key[48:84] + msg_key).digest()
    aes_key, aes_iv = a[:8] + b[8:24] + a[24:32], b[:8] + a[8:24] + b[24:32]
    return state.auth_key.key_id + msg_key + ige_encrypt(plain, aes_key, aes_iv)


def server_decrypt(state, data):
    key = state.auth_key.key
    msg_key = data[8:24]
    a = hashlib.sha256(msg_key + key[0:36]).digest()
    b = hashlib.sha256(key[40:76] + msg_key).digest()
    plain = ige_decrypt(data[24:], a[:8] + b[8:24] + a[24:32], b[:8] + a[8:24] + b[24:32])
    assert hashlib.sha256(key[88:120] + plain).digest()[8:24] == msg_key
    length = struct.unpack("<i", plain[28:32])[0]
    return plain[32:32 + length]


class MTProtoTest(unittest.TestCase):
    def test_keys_and_factor(self):
        self.assertEqual(len(load_keys()), 3)
        self.assertEqual(factorize(0x17ED48941A08F981), (1229739323, 1402015859))

    def test_encrypt_both_ways(self):
        state = MTProtoState(AuthKey(os.urandom(256)), salt=7)
        body = bytes(functions.help.GetConfigRequest())
        self.assertEqual(server_decrypt(state, state.encrypt(state.new_msg_id(), 1, body)), body)
        pong = bytes(types.Pong(msg_id=5, ping_id=6))
        msg_id, _seq, received = state.decrypt(server_encrypt(state, 123 << 32 | 1, 1, pong))
        self.assertEqual(received, pong)

    def test_rpc_result_and_push(self):
        async def run():
            pushed = []
            sender = MTProtoSender(MemorySession(), lambda q: q, pushed.append)
            sender.state = MTProtoState(AuthKey(os.urandom(256)))
            future = asyncio.get_running_loop().create_future()
            request = functions.help.GetNearestDcRequest()
            from pyeitaa.network.mtproto.sender import _Pending
            pending = _Pending(request, bytes(request), future)
            pending.msg_id = 1000
            sender._pending[1000] = pending
            result = bytes(types.NearestDc(country="IR", this_dc=1, nearest_dc=1))
            rpc = struct.pack("<Iq", 0xF35C6D01, 1000) + result
            update = bytes(types.UpdateShort(update=types.UpdateUserStatus(
                user_id=1, status=types.UserStatusOnline(expires=1)), date=1))
            container = struct.pack("<Ii", 0x73F1F8DC, 2)
            container += struct.pack("<qii", 2001, 1, len(rpc)) + rpc
            container += struct.pack("<qii", 2005, 3, len(update)) + update
            sender._process(3001, 0, container)
            return (await future).country, type(pushed[0]).__name__, sorted(sender._acks)

        country, pushed, acks = asyncio.run(run())
        self.assertEqual((country, pushed, acks), ("IR", "UpdateShort", [2001, 2005]))

    def test_obfuscated_transport_roundtrip(self):
        async def run():
            received = []

            async def handle(reader, writer):
                header = await reader.readexactly(64)
                reverse = header[8:56][::-1]
                dec = CTR(header[8:40], header[40:56])
                enc = CTR(reverse[:32], reverse[32:48])
                plain_header = dec(header)
                received.append(plain_header[56:60])
                length = struct.unpack("<I", dec(await reader.readexactly(4)))[0]
                payload = dec(await reader.readexactly(length))
                writer.write(enc(struct.pack("<I", len(payload)) + payload[::-1]))
                await writer.drain()

            server = await asyncio.start_server(handle, "127.0.0.1", 0)
            port = server.sockets[0].getsockname()[1]
            transport = ObfuscatedTransport("127.0.0.1", port)
            await transport.connect()
            await transport.send(b"abcdefgh")
            answer = await transport.recv()
            await transport.close()
            server.close()
            return received[0], answer

        tag, answer = asyncio.run(run())
        self.assertEqual((tag, answer), (b"\xee\xee\xee\xee", b"hgfedcba"))


if __name__ == "__main__":
    unittest.main()
