"""
Request sender: wraps a serialized request in `eitaaObject` together with the
session token and device id, sends it and decodes the answer.

Token life cycle handled here:
    INVALID_LOGIN / eitaa_updates_expire_token / eitaa_token_updating
        -> eitaaRefreshToken(app_info) -> eitaa_updates_token(token) -> retry
"""
import asyncio
import logging
import time

from ..errors import TokenRefreshError, rpc_message_to_error
from ..tl.tlobject import BinaryReader, TLObject

LAYER = 135
WEB_FLAGS = 128
MAX_TOKEN_RETRIES = 7

_log = logging.getLogger(__name__)


class EitaaSender:
    def __init__(self, connection, session, app_info_factory, layer=LAYER, flags=WEB_FLAGS):
        self.connection = connection
        self.session = session
        self._app_info = app_info_factory
        self.layer = layer
        self.flags = flags
        self._refresh_lock = asyncio.Lock()
        self._last_msg_id = 0

    def next_msg_id(self):
        now = time.time()
        seconds = int(now)
        msg_id = (seconds << 32) | ((int((now - seconds) * 1e6) << 2) & 0xFFFFFFFC)
        if msg_id <= self._last_msg_id:
            msg_id = self._last_msg_id + 4
        self._last_msg_id = msg_id
        return msg_id

    def pack(self, request_bytes):
        from ..tl.functions import EitaaObjectRequest
        wrapper = EitaaObjectRequest(token=self.session.token or "", imei=self.session.imei,
                                     packed_data=request_bytes, layer=self.layer, flags=self.flags)
        return wrapper._bytes()

    async def raw_send(self, request, pool="client", channel="main"):
        payload = self.pack(bytes(request))
        data = await self.connection.send(payload, pool=pool, channel=channel)
        expected = getattr(request, "_RESULT", None)
        return BinaryReader(data).read_object(expected)

    async def send(self, request, pool="client", channel="main"):
        attempt = 0
        while True:
            result = await self.raw_send(request, pool, channel)
            name = type(result).__name__
            if name in ("Error", "EittaError", "RpcError"):
                code = getattr(result, "code", None) or getattr(result, "error_code", None)
                text = getattr(result, "text", None) or getattr(result, "error_message", "") or ""
                if code == 401 and text == "INVALID_LOGIN" and self.session.token and attempt < MAX_TOKEN_RETRIES:
                    attempt += 1
                    await self.refresh_token()
                    continue
                raise rpc_message_to_error(code, text, request)
            if name in ("EitaaUpdatesExpireToken", "EitaaUpdatesExpireTokenRequest", "EitaaTokenUpdating", "EitaaTokenUpdatingRequest") and attempt < MAX_TOKEN_RETRIES:
                attempt += 1
                await self.refresh_token()
                continue
            if name in ("EitaaUpdatesToken", "EitaaUpdatesTokenRequest") and attempt < MAX_TOKEN_RETRIES:
                attempt += 1
                self.session.token = result.token
                continue
            token = getattr(result, "token", None)
            if name == "Authorization" and token:
                self.session.token = token
            return result

    async def refresh_token(self):
        async with self._refresh_lock:
            from ..tl.functions import EitaaRefreshTokenRequest
            _log.info("Refreshing session token")
            result = await self.raw_send(EitaaRefreshTokenRequest(app_info=self._app_info()))
            if type(result).__name__ != "EitaaUpdatesToken":
                raise TokenRefreshError(result)
            self.session.token = result.token
            return result
