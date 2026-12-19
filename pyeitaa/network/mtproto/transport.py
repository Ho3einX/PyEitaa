"""
TCP transport: obfuscated framing over a plain socket.

The 64 byte random header carries the AES-CTR keys for both directions and the
inner framing tag. Packets use the "intermediate" framing (4 byte length + payload).
"""
import asyncio
import os
import struct

from ...crypto.fast import CTR
from ...errors import TransportError

INTERMEDIATE = b"\xee\xee\xee\xee"
PADDED = b"\xdd\xdd\xdd\xdd"
_FORBIDDEN_STARTS = (b"HEAD", b"POST", b"GET ", b"OPTI", b"\x16\x03\x01\x02", INTERMEDIATE, PADDED)


class ObfuscatedTransport:
    def __init__(self, host, port, timeout=10, tag=INTERMEDIATE, dc_id=None):
        self.host = host
        self.port = port
        self.timeout = timeout
        self.tag = tag
        self.dc_id = dc_id
        self._reader = None
        self._writer = None
        self._encrypt = None
        self._decrypt = None
        self._write_lock = asyncio.Lock()

    @property
    def connected(self):
        return self._writer is not None and not self._writer.is_closing()

    def _header(self):
        while True:
            header = bytearray(os.urandom(64))
            if header[0] == 0xEF or bytes(header[:4]) in _FORBIDDEN_STARTS or header[4:8] == bytes(4):
                continue
            break
        header[56:60] = self.tag
        if self.dc_id is not None:
            header[60:62] = struct.pack("<h", self.dc_id)
        reversed_part = bytes(header[8:56])[::-1]
        self._encrypt = CTR(bytes(header[8:40]), bytes(header[40:56]))
        self._decrypt = CTR(reversed_part[:32], reversed_part[32:48])
        encrypted = self._encrypt(bytes(header))
        return bytes(header[:56]) + encrypted[56:64]

    async def connect(self):
        try:
            self._reader, self._writer = await asyncio.wait_for(
                asyncio.open_connection(self.host, self.port), self.timeout)
        except (OSError, asyncio.TimeoutError) as exc:
            raise TransportError("Cannot connect to %s:%s (%s)" % (self.host, self.port, exc))
        self._writer.write(self._header())
        await self._writer.drain()

    async def send(self, payload):
        if self.tag == PADDED:
            payload = payload + os.urandom(os.urandom(1)[0] % 16)
        frame = struct.pack("<I", len(payload)) + payload
        async with self._write_lock:
            if not self.connected:
                raise TransportError("Not connected")
            self._writer.write(self._encrypt(frame))
            await self._writer.drain()

    async def recv(self):
        try:
            length = struct.unpack("<I", self._decrypt(await self._reader.readexactly(4)))[0]
            data = self._decrypt(await self._reader.readexactly(length))
        except (asyncio.IncompleteReadError, OSError) as exc:
            raise TransportError("Connection closed by %s:%s (%s)" % (self.host, self.port, exc))
        if len(data) == 4:
            code = struct.unpack("<i", data)[0]
            raise TransportError("Transport error %d from server" % code)
        return data

    async def close(self):
        if self._writer is not None:
            self._writer.close()
            try:
                await self._writer.wait_closed()
            except OSError:
                pass
        self._writer = self._reader = None
