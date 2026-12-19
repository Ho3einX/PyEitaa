"""Connection, session and raw invocation."""
import asyncio
import logging
import os
import platform

from .. import version
from ..crypto import generate_imei
from ..network import HttpConnection, EitaaSender, LAYER
from ..sessions import Session, SQLiteSession, MemorySession
from ..tl import TLRequest, types

DEFAULT_API_ID = 1025907
DEFAULT_API_HASH = "452b0359b988148995f22ff0f4229750"
ANDROID_API_ID = 1782360
ANDROID_API_HASH = "0d870902a3e09e7cdc57e5d7bd68da6b"

with open(os.path.join(os.path.dirname(os.path.dirname(__file__)), "tl", "no_send.json")) as _handle:
    import json as _json
    UNSUPPORTED_METHODS = frozenset(_json.load(_handle))


class BaseClient:
    """
    session          a file name (SQLite), a Session instance, or None for memory only
    api_id/api_hash  defaults are the values the web client uses
    proxy            "http://host:port" for an HTTP CONNECT proxy
    connection       "http" (web protocol, token based) or "tcp" (MTProto 2.0 push socket, real time)
    server           (host, port) for the TCP connection
    updates_interval       seconds between update polls when idle
    fast_updates_interval  seconds between polls right after activity
    """

    def __init__(self, session="pyeitaa", api_id=DEFAULT_API_ID, api_hash=DEFAULT_API_HASH, *,
                 account_number=1, proxy=None, timeout=30, request_retries=3, device_model=None,
                 system_version=None, app_version=None, lang_code="fa", receive_updates=True,
                 updates_interval=1.0, fast_updates_interval=0.3, loop=None, base_logger=None,
                 connection="http", server=None, rsa_pad=False):
        if isinstance(session, Session):
            self.session = session
        elif session is None:
            self.session = MemorySession()
        else:
            self.session = SQLiteSession(str(session))
        self.connection_mode = connection
        if connection == "tcp" and int(api_id) == DEFAULT_API_ID:
            api_id, api_hash = ANDROID_API_ID, ANDROID_API_HASH
        self.api_id = int(api_id)
        self.api_hash = api_hash
        self.account_number = account_number
        self.device_model = device_model or platform.node() or "PyEitaa"
        self.system_version = system_version or platform.system() or "Linux"
        self.app_version = app_version or version.__version__
        self.lang_code = lang_code
        self.receive_updates = receive_updates
        self.updates_interval = updates_interval
        self.fast_updates_interval = fast_updates_interval
        self._log = base_logger or logging.getLogger("pyeitaa")
        self._loop = loop
        if not self.session.imei:
            self.session.imei = generate_imei(account_number)
        self._connection = HttpConnection(timeout=timeout, proxy=proxy, retries=request_retries)
        if connection == "tcp":
            from ..network.mtproto import MTProtoSender, DEFAULT_HOST, DEFAULT_PORT
            host, port = server or (DEFAULT_HOST, DEFAULT_PORT)
            self._sender = MTProtoSender(self.session, self._init_connection, self._on_push, host=host,
                                         port=port, timeout=timeout, rsa_pad=rsa_pad)
            if updates_interval == 1.0:
                self.updates_interval = 30.0
                self.fast_updates_interval = 30.0
        elif connection == "http":
            self._sender = EitaaSender(self._connection, self.session, self._app_info, layer=LAYER)
        else:
            raise ValueError("connection must be 'http' or 'tcp'")
        self._self_id = None
        self._self_user = None
        self._connected = False
        self._entity_cache = {}
        self._init_updates()

    @property
    def loop(self):
        if self._loop is None:
            try:
                self._loop = asyncio.get_running_loop()
            except RuntimeError:
                self._loop = asyncio.new_event_loop()
                asyncio.set_event_loop(self._loop)
        elif self._loop.is_closed():
            self._loop = asyncio.new_event_loop()
            asyncio.set_event_loop(self._loop)
        return self._loop

    def _app_info(self):
        return types.EitaaAppInfo(build_version=self.api_id, device_model=self.device_model,
                                  system_version=self.system_version, app_version=self.app_version,
                                  lang_code=self.lang_code, sign="")

    def _init_connection(self, query):
        from ..tl.functions import InvokeWithLayerRequest, InitConnectionRequest
        return InvokeWithLayerRequest(layer=LAYER, query=InitConnectionRequest(
            api_id=self.api_id, device_model=self.device_model, system_version=self.system_version,
            app_version=self.app_version, system_lang_code=self.lang_code, lang_pack="android",
            lang_code=self.lang_code, query=query))

    def _on_push(self, obj):
        self._process_entities(obj)
        self._feed_result_updates(obj)

    async def connect(self):
        if self.connection_mode == "tcp":
            await self._sender.connect()
        self._connected = True
        await self(self._config_request())
        return True

    @staticmethod
    def _config_request():
        from ..tl.functions.help import GetConfigRequest
        return GetConfigRequest()

    def is_connected(self):
        return self._connected

    async def disconnect(self):
        await self._stop_updates()
        if self.connection_mode == "tcp":
            await self._sender.disconnect()
        self._connected = False
        self._connection.close()
        self.session.save()

    async def _call(self, request, pool="client", channel="main"):
        if isinstance(request, (list, tuple)):
            return await asyncio.gather(*(self._call(r, pool, channel) for r in request))
        if not isinstance(request, TLRequest):
            raise TypeError("You can only invoke requests, not %s" % type(request).__name__)
        if request.QUALNAME in UNSUPPORTED_METHODS:
            self._log.warning("%s is not sent by the official web client and may be rejected", request.QUALNAME)
        result = await self._sender.send(request, pool=pool, channel=channel)
        self._process_entities(result)
        self._feed_result_updates(result)
        return result

    async def __call__(self, request, pool="client"):
        return await self._call(request, pool)

    def _process_entities(self, result):
        users = getattr(result, "users", None)
        chats = getattr(result, "chats", None)
        user = getattr(result, "user", None)
        if isinstance(result, list):
            users = [x for x in result if isinstance(x, types.User)]
        if user is not None and isinstance(user, types.User):
            users = list(users or []) + [user]
        for entity in list(users or ()) + list(chats or ()):
            if isinstance(entity, (types.User, types.Chat, types.Channel, types.ChannelForbidden,
                                   types.ChatForbidden)):
                from ..utils import get_peer_id
                self._entity_cache[get_peer_id(entity)] = entity
                if isinstance(entity, types.User) and entity.is_self:
                    self._self_id = entity.id
                    self._self_user = entity
        if users or chats:
            self.session.process_entities(_EntityBag(users or [], chats or []))

    async def __aenter__(self):
        await self._start_default()
        return self

    async def __aexit__(self, *args):
        await self.disconnect()

    def __enter__(self):
        self.loop.run_until_complete(self._start_default())
        return self

    def __exit__(self, *args):
        if not self.loop.is_closed():
            self.loop.run_until_complete(self.disconnect())

    async def _start_default(self):
        import getpass
        return await self._start(lambda: input("Phone number: "), lambda: getpass.getpass("Password: "),
                                 None, "New User", "", 3)


class _EntityBag:
    def __init__(self, users, chats):
        self.users = users
        self.chats = chats
