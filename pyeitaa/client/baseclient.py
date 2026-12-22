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
from ..tl.tlobject import TLObject

DEFAULT_API_ID = 1025907
DEFAULT_API_HASH = "452b0359b988148995f22ff0f4229750"

with open(os.path.join(os.path.dirname(os.path.dirname(__file__)), "tl", "no_send.json")) as _handle:
    import json as _json
    UNSUPPORTED_METHODS = frozenset(_json.load(_handle))


def _carries_upload(obj, depth=0):
    """
    True when a request references a file uploaded with saveFilePart. Eitaa keeps the
    uploaded parts on the upload server that received them, so the request that uses
    the file (sendMedia, uploadMedia, uploadProfilePhoto, editPhoto ...) must go to the
    same upload connection, exactly like the official web client does.
    """
    if depth > 6 or obj is None:
        return False
    if isinstance(obj, (types.InputFile, types.InputFileBig)):
        return True
    if isinstance(obj, (list, tuple)):
        return any(_carries_upload(item, depth + 1) for item in obj)
    if isinstance(obj, TLObject):
        return any(_carries_upload(value, depth + 1) for value in vars(obj).values()
                   if isinstance(value, (TLObject, list, tuple)))
    return False


class BaseClient:
    """
    session          a file name (SQLite), a Session instance, or None for memory only
    api_id/api_hash  defaults are the values the web client uses
    proxy            "http://host:port" for an HTTP CONNECT proxy
    verify_ssl       "auto" (default) verifies TLS and, for a host whose certificate this system does not
                     trust, continues over MTProto encryption alone; True always verifies; False never does
    updates_interval       seconds between update polls when idle
    fast_updates_interval  seconds between polls right after activity
    """

    def __init__(self, session="pyeitaa", api_id=DEFAULT_API_ID, api_hash=DEFAULT_API_HASH, *,
                 account_number=1, proxy=None, timeout=30, request_retries=3, device_model=None,
                 system_version=None, app_version=None, lang_code="fa", receive_updates=True,
                 updates_interval=1.0, fast_updates_interval=0.3, loop=None, base_logger=None,
                 verify_ssl="auto"):
        if isinstance(session, Session):
            self.session = session
        elif session is None:
            self.session = MemorySession()
        else:
            self.session = SQLiteSession(str(session))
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
        self._connection = HttpConnection(timeout=timeout, proxy=proxy, retries=request_retries,
                                          verify_ssl=verify_ssl)
        self._sender = EitaaSender(self._connection, self.session, self._app_info, layer=LAYER)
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

    async def connect(self):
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
        self._connected = False
        self._connection.close()
        self.session.save()

    async def _call(self, request, pool="client", channel="main"):
        if isinstance(request, (list, tuple)):
            return await asyncio.gather(*(self._call(r, pool, channel) for r in request))
        if not isinstance(request, TLRequest):
            raise TypeError("You can only invoke requests, not %s" % type(request).__name__)
        if pool == "client" and _carries_upload(request):
            pool, channel = "upload", "upload"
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
