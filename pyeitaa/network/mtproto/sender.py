"""
Encrypted MTProto 2.0 session over the obfuscated TCP transport.

This is the channel the official Android client uses. The connection stays open,
so the server pushes updates the moment they happen; they are handed to
`update_callback` while answers to requests resolve their futures.
"""
import asyncio
import hashlib
import logging
import os
import struct
import time
import zlib

from ...crypto.fast import ige_decrypt, ige_encrypt
from ...errors import TransportError, rpc_message_to_error
from ...tl import functions, types
from ...tl.tlobject import BinaryReader, BinaryWriter, GZIP_ID
from .authenticator import AuthKey, do_authentication
from .transport import ObfuscatedTransport

RPC_RESULT_ID = 0xF35C6D01
CONTAINER_ID = 0x73F1F8DC
RPC_ERROR_ID = 0x2144CA19

DEFAULT_HOST = "2.189.58.63"
DEFAULT_PORT = 443

_log = logging.getLogger(__name__)


def _sha256(*parts):
    return hashlib.sha256(b"".join(parts)).digest()


class MTProtoState:
    def __init__(self, auth_key, time_offset=0, salt=0):
        self.auth_key = auth_key
        self.time_offset = time_offset
        self.salt = salt
        self.reset()

    def reset(self):
        self.session_id = os.urandom(8)
        self._sequence = 0
        self._last_msg_id = 0

    def new_msg_id(self):
        now = time.time() + self.time_offset
        msg_id = (int(now) << 32) | (int((now % 1) * 2 ** 30) << 2)
        if msg_id <= self._last_msg_id:
            msg_id = self._last_msg_id + 4
        self._last_msg_id = msg_id
        return msg_id

    def next_seq_no(self, content_related):
        if content_related:
            result = self._sequence * 2 + 1
            self._sequence += 1
            return result
        return self._sequence * 2

    def update_time_offset(self, correct_msg_id):
        old = self.time_offset
        self.time_offset = (correct_msg_id >> 32) - int(time.time())
        self._last_msg_id = 0
        return self.time_offset != old

    def _key_iv(self, msg_key, outgoing):
        x = 0 if outgoing else 8
        key = self.auth_key.key
        a = _sha256(msg_key, key[x:x + 36])
        b = _sha256(key[x + 40:x + 76], msg_key)
        return a[:8] + b[8:24] + a[24:32], b[:8] + a[8:24] + b[24:32]

    def encrypt(self, msg_id, seq_no, body):
        plain = (struct.pack("<q", self.salt) + self.session_id + struct.pack("<qii", msg_id, seq_no, len(body))
                 + body)
        padding = 16 - len(plain) % 16 + 16 * (1 + os.urandom(1)[0] % 4)
        plain += os.urandom(padding)
        msg_key = _sha256(self.auth_key.key[88:120], plain)[8:24]
        key, iv = self._key_iv(msg_key, True)
        return self.auth_key.key_id + msg_key + ige_encrypt(plain, key, iv)

    def decrypt(self, data):
        if len(data) < 24:
            raise TransportError("Packet too short")
        if data[:8] != self.auth_key.key_id:
            raise TransportError("Server replied with a different auth key")
        msg_key = data[8:24]
        key, iv = self._key_iv(msg_key, False)
        plain = ige_decrypt(data[24:], key, iv)
        if _sha256(self.auth_key.key[96:128], plain)[8:24] != msg_key:
            raise TransportError("msg_key mismatch")
        reader = BinaryReader(plain)
        reader.read_long()
        if reader.read_raw(8) != self.session_id:
            raise TransportError("Wrong session id")
        msg_id = reader.read_long()
        seq_no = reader.read_int()
        length = reader.read_int()
        return msg_id, seq_no, reader.read_raw(length)


class _Pending:
    __slots__ = ("request", "body", "future", "msg_id", "container_id")

    def __init__(self, request, body, future):
        self.request = request
        self.body = body
        self.future = future
        self.msg_id = None
        self.container_id = None


class MTProtoSender:
    """
    Drop-in replacement for the HTTP sender: `await sender.send(request)`.

    session          keeps the auth key, salt and time offset between runs
    init_request     callable(query) -> the invokeWithLayer(initConnection(query)) wrapper
    update_callback  called with every object the server pushes on its own
    """

    def __init__(self, session, init_request, update_callback=None, host=DEFAULT_HOST, port=DEFAULT_PORT,
                 dc_id=1, timeout=10, rsa_pad=False, retries=5, ping_interval=30):
        self.session = session
        self._init_request = init_request
        self.update_callback = update_callback
        self.host = host
        self.port = port
        self.dc_id = dc_id
        self.timeout = timeout
        self.rsa_pad = rsa_pad
        self.retries = retries
        self.ping_interval = ping_interval
        self.state = None
        self.transport = None
        self._pending = {}
        self._outbox = asyncio.Queue()
        self._acks = []
        self._tasks = []
        self._connected = False
        self._connection_inited = False
        self._connect_lock = asyncio.Lock()
        self._user_disconnected = False

    def _load_key(self):
        stored = self.session.get_value("mtproto_auth_key")
        if not stored:
            return None
        return MTProtoState(AuthKey(bytes.fromhex(stored)), int(self.session.get_value("mtproto_time_offset") or 0),
                            int(self.session.get_value("mtproto_salt") or 0))

    def _save_key(self):
        self.session.set_value("mtproto_auth_key", self.state.auth_key.key.hex())
        self.session.set_value("mtproto_time_offset", str(self.state.time_offset))
        self.session.set_value("mtproto_salt", str(self.state.salt))

    async def connect(self):
        async with self._connect_lock:
            if self._connected:
                return
            self._user_disconnected = False
            last_error = None
            for attempt in range(self.retries):
                try:
                    await self._connect_once()
                    return
                except (TransportError, OSError, asyncio.TimeoutError) as exc:
                    last_error = exc
                    _log.warning("TCP connect attempt %d failed: %s", attempt + 1, exc)
                    await asyncio.sleep(min(10, 1 + attempt * 2))
            raise TransportError("Could not reach %s:%s: %s" % (self.host, self.port, last_error))

    async def _connect_once(self):
        self.transport = ObfuscatedTransport(self.host, self.port, self.timeout, dc_id=self.dc_id)
        await self.transport.connect()
        if self.state is None:
            self.state = self._load_key()
        if self.state is None:
            auth_key, offset, salt = await do_authentication(self.transport, self.dc_id, self.rsa_pad)
            self.state = MTProtoState(auth_key, offset, salt)
            self._save_key()
        else:
            self.state.reset()
        self._connection_inited = False
        self._connected = True
        loop = asyncio.get_running_loop()
        self._tasks = [loop.create_task(self._send_loop()), loop.create_task(self._recv_loop()),
                       loop.create_task(self._ping_loop())]
        for pending in list(self._pending.values()):
            self._outbox.put_nowait(pending)

    async def disconnect(self):
        self._user_disconnected = True
        await self._teardown()
        for pending in self._pending.values():
            if not pending.future.done():
                pending.future.set_exception(ConnectionError("Disconnected"))
        self._pending.clear()

    async def _teardown(self):
        self._connected = False
        current = asyncio.current_task()
        for task in self._tasks:
            if task is not current:
                task.cancel()
        self._tasks = []
        if self.transport is not None:
            await self.transport.close()

    async def _reconnect(self, reason):
        if self._user_disconnected:
            return
        _log.warning("Reconnecting: %s", reason)
        await self._teardown()
        try:
            await self.connect()
        except TransportError as exc:
            for pending in self._pending.values():
                if not pending.future.done():
                    pending.future.set_exception(exc)
            self._pending.clear()

    async def send(self, request, pool="client", channel="main"):
        if not self._connected:
            await self.connect()
        future = asyncio.get_running_loop().create_future()
        pending = _Pending(request, None, future)
        self._outbox.put_nowait(pending)
        return await future

    def _wrap(self, request):
        if not self._connection_inited and getattr(request, "QUALNAME", "").find(".") != -1:
            self._connection_inited = True
            return bytes(self._init_request(request))
        return bytes(request)

    async def _send_loop(self):
        while self._connected:
            first = await self._outbox.get()
            batch = [first]
            while not self._outbox.empty() and len(batch) < 100:
                batch.append(self._outbox.get_nowait())
            messages = []
            for pending in batch:
                if pending.future.done():
                    continue
                if pending.body is None:
                    pending.body = self._wrap(pending.request)
                pending.msg_id = self.state.new_msg_id()
                messages.append((pending.msg_id, self.state.next_seq_no(True), pending.body))
                self._pending[pending.msg_id] = pending
            if self._acks:
                ack = bytes(types.MsgsAck(msg_ids=self._acks[:8192]))
                del self._acks[:8192]
                messages.append((self.state.new_msg_id(), self.state.next_seq_no(False), ack))
            if not messages:
                continue
            if len(messages) == 1:
                msg_id, seq_no, body = messages[0]
            else:
                writer = BinaryWriter()
                writer.write_int(CONTAINER_ID)
                writer.write_int(len(messages))
                for inner_id, inner_seq, inner_body in messages:
                    writer.write_raw(struct.pack("<qii", inner_id, inner_seq, len(inner_body)) + inner_body)
                msg_id, seq_no, body = self.state.new_msg_id(), self.state.next_seq_no(False), writer.get_bytes()
                for pending in batch:
                    pending.container_id = msg_id
            try:
                await self.transport.send(self.state.encrypt(msg_id, seq_no, body))
            except TransportError as exc:
                asyncio.ensure_future(self._reconnect(exc))
                return

    async def _recv_loop(self):
        while self._connected:
            try:
                data = await self.transport.recv()
                msg_id, seq_no, body = self.state.decrypt(data)
            except asyncio.CancelledError:
                raise
            except TransportError as exc:
                asyncio.ensure_future(self._reconnect(exc))
                return
            try:
                self._process(msg_id, seq_no, body)
            except Exception:
                _log.exception("Failed to process a server message")

    async def _ping_loop(self):
        while self._connected:
            await asyncio.sleep(self.ping_interval)
            ping = functions.PingDelayDisconnectRequest(ping_id=int.from_bytes(os.urandom(8), "little", signed=True),
                                                        disconnect_delay=self.ping_interval + 45)
            future = asyncio.get_running_loop().create_future()
            self._outbox.put_nowait(_Pending(ping, bytes(ping), future))

    def _process(self, msg_id, seq_no, body):
        if seq_no % 2:
            self._acks.append(msg_id)
        constructor = struct.unpack("<I", body[:4])[0]
        if constructor == CONTAINER_ID:
            reader = BinaryReader(body[4:])
            for _ in range(reader.read_int()):
                inner_id = reader.read_long()
                inner_seq = reader.read_int()
                length = reader.read_int()
                self._process(inner_id, inner_seq, reader.read_raw(length))
            return
        if constructor == GZIP_ID:
            data = BinaryReader(body[4:]).read_bytes()
            self._process(msg_id, seq_no, zlib.decompress(data, 47))
            return
        if constructor == RPC_RESULT_ID:
            self._handle_result(body)
            return
        obj = BinaryReader(body).read_object()
        name = type(obj).__name__
        if name == "Pong":
            self._resolve(obj.msg_id, obj)
        elif name == "BadServerSalt":
            self.state.salt = obj.new_server_salt
            self._save_key()
            self._resend(obj.bad_msg_id)
        elif name == "BadMsgNotification":
            if obj.error_code in (16, 17):
                self.state.update_time_offset(msg_id)
                self._save_key()
            elif obj.error_code in (32, 33):
                self.state.reset()
            self._resend(obj.bad_msg_id)
        elif name == "NewSessionCreated":
            self.state.salt = obj.server_salt
            self._save_key()
        elif name in ("MsgsAck", "MsgDetailedInfo", "MsgNewDetailedInfo", "FutureSalts", "DestroySessionOk",
                      "DestroySessionNone"):
            return
        elif self.update_callback is not None:
            self.update_callback(obj)

    def _handle_result(self, body):
        reader = BinaryReader(body[4:])
        req_msg_id = reader.read_long()
        pending = self._pending.pop(req_msg_id, None)
        inner_id = struct.unpack("<I", body[12:16])[0]
        if inner_id == RPC_ERROR_ID:
            reader.read_int(signed=False)
            code = reader.read_int()
            message = reader.read_string()
            if pending and not pending.future.done():
                pending.future.set_exception(rpc_message_to_error(code, message, pending.request))
            return
        if pending is None:
            return
        try:
            result = reader.read_object(getattr(pending.request, "_RESULT", None))
        except Exception as exc:
            if not pending.future.done():
                pending.future.set_exception(exc)
            return
        if not pending.future.done():
            pending.future.set_result(result)

    def _resolve(self, msg_id, value):
        pending = self._pending.pop(msg_id, None)
        if pending is not None and not pending.future.done():
            pending.future.set_result(value)

    def _resend(self, bad_msg_id):
        targets = [p for p in self._pending.values() if p.msg_id == bad_msg_id or p.container_id == bad_msg_id]
        for pending in targets:
            self._pending.pop(pending.msg_id, None)
            pending.container_id = None
            self._outbox.put_nowait(pending)
