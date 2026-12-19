"""Offline tests: serialization, crypto and event dispatch. Run with python -m unittest."""
import asyncio
import os
import unittest

from pyeitaa import EitaaClient, events, functions, types
from pyeitaa.crypto import AES256, aes_ige_decrypt, aes_ige_encrypt, compute_check, generate_imei
from pyeitaa.crypto.password import sha256
from pyeitaa.errors import FloodWaitError, SessionPasswordNeededError, rpc_message_to_error


class SerializationTest(unittest.TestCase):
    def test_send_message_roundtrip(self):
        request = functions.messages.SendMessageRequest(peer=types.InputPeerSelf(), message="hi",
                                                        random_id=1, silent=True)
        self.assertEqual(bytes(request).hex(), "70380c5220000000c97ea07d026869000100000000000000")

    def test_object_roundtrip(self):
        message = types.Message(id=5, peer_id=types.PeerUser(user_id=42), date=1, message="salam")
        update = types.Updates(updates=[types.UpdateNewMessage(message=message, pts=1, pts_count=1)],
                               users=[], chats=[], date=1, seq=0)
        parsed = types.Updates.from_bytes(bytes(update))
        self.assertEqual(parsed.updates[0].message.message, "salam")


class CryptoTest(unittest.TestCase):
    def test_aes_vector(self):
        key = bytes(range(32))
        block = bytes.fromhex("00112233445566778899aabbccddeeff")
        self.assertEqual(AES256(key).encrypt(block).hex(), "8ea2b7ca516745bfeafc49904b496089")

    def test_ige_roundtrip(self):
        key, iv, data = os.urandom(32), os.urandom(32), os.urandom(64)
        self.assertEqual(aes_ige_decrypt(aes_ige_encrypt(data, key, iv), key, iv), data)

    def test_imei(self):
        self.assertEqual(len(generate_imei(1)), 20)
        self.assertTrue(generate_imei(1, "+98 912 000 0000").endswith("1__web"))

    def test_srp(self):
        from pyeitaa.crypto.password import _ph2
        prime = (1 << 2047) | 12345
        g, salt1, salt2 = 3, os.urandom(8), os.urandom(16)
        x = int.from_bytes(_ph2("secret", salt1, salt2), "big")
        v = pow(g, x, prime)
        k = int.from_bytes(sha256(prime.to_bytes(256, "big"), g.to_bytes(256, "big")), "big")
        b = int.from_bytes(os.urandom(256), "big")
        big_b = (k * v + pow(g, b, prime)) % prime
        account = {"current_algo": {"_": "passwordKdfAlgoSHA256SHA256PBKDF2HMACSHA512iter100000SHA256ModPow",
                                    "p": prime.to_bytes(256, "big"), "g": g, "salt1": salt1, "salt2": salt2},
                   "srp_B": big_b.to_bytes(256, "big"), "srp_id": 7}
        check = compute_check("secret", account)
        big_a = int.from_bytes(check["A"], "big")
        u = int.from_bytes(sha256(check["A"], big_b.to_bytes(256, "big")), "big")
        secret = pow(big_a * pow(v, u, prime), b, prime)
        key = sha256(secret.to_bytes(256, "big"))
        hp, hg = sha256(prime.to_bytes(256, "big")), sha256(g.to_bytes(256, "big"))
        m1 = sha256(bytes(i ^ j for i, j in zip(hp, hg)), sha256(salt1), sha256(salt2), check["A"],
                    big_b.to_bytes(256, "big"), key)
        self.assertEqual(m1, check["M1"])


class ErrorTest(unittest.TestCase):
    def test_mapping(self):
        self.assertIsInstance(rpc_message_to_error(420, "FLOOD_WAIT_9"), FloodWaitError)
        self.assertEqual(rpc_message_to_error(420, "FLOOD_WAIT_9").seconds, 9)
        self.assertIsInstance(rpc_message_to_error(401, "SESSION_PASSWORD_NEEDED"), SessionPasswordNeededError)


class EventTest(unittest.TestCase):
    def test_dispatch_and_dedup(self):
        async def run():
            client = EitaaClient(None)
            client._self_id = 1
            client._update_queue = asyncio.Queue()
            seen = []

            @client.on(events.NewMessage(incoming=True, pattern=r"(?i)^ping"))
            async def handler(event):
                seen.append(event.text)

            message = types.Message(id=5, peer_id=types.PeerUser(user_id=42), from_id=types.PeerUser(user_id=42),
                                    date=1, message="Ping")
            client._queue_update(types.UpdateNewMessage(message=message, pts=1, pts_count=1))
            client._queue_update(types.UpdateNewMessage(message=message, pts=1, pts_count=1))
            while not client._update_queue.empty():
                await client._dispatch_update(client._update_queue.get_nowait())
            return seen

        self.assertEqual(asyncio.run(run()), ["Ping"])


if __name__ == "__main__":
    unittest.main()
