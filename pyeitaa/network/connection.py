"""
HTTPS connection to the Eitaa servers.

Every request is one POST whose body is an `eitaaObject`; the response body is
one plain TL object. Three server pools exist: client, upload and download.
"""
import asyncio
import random
import logging
import ssl
import http.client
import threading
import urllib.parse

from ..errors import TransportError

CLIENT_SERVERS = (
    "https://hasan.eitaa.ir/eitaa/", "https://hosna.eitaa.ir/eitaa/", "https://armita.eitaa.ir/eitaa/",
    "https://majid.eitaa.ir/eitaa/", "https://alireza.eitaa.ir/eitaa/", "https://mostafa.eitaa.ir/eitaa/",
    "https://sajad.eitaa.ir/eitaa/", "https://bagher.eitaa.ir/eitaa/", "https://sadegh.eitaa.ir/eitaa/",
    "https://kazem.eitaa.ir/eitaa/",
)
DOWNLOAD_SERVERS = (
    "https://mohsen.eitaa.com/eitaa/", "https://ghasem.eitaa.com/eitaa/", "https://hadi.eitaa.com/eitaa/",
    "https://hossein.eitaa.com/eitaa/", "https://vahid.eitaa.com/eitaa/",
)
UPLOAD_SERVERS = (
    "https://alzheimer.eitaa.com/eitaa/", "https://fateme.eitaa.com/eitaa/", "https://ali.eitaa.com/eitaa/",
    "https://meysam.eitaa.com/eitaa/",
)
POOLS = {"client": CLIENT_SERVERS, "upload": UPLOAD_SERVERS, "download": DOWNLOAD_SERVERS}

DEFAULT_HEADERS = {
    "User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36",
    "Origin": "https://web.eitaa.com",
    "Referer": "https://web.eitaa.com/",
    "Content-Type": "application/octet-stream",
}


def _verified_context():
    context = ssl.create_default_context()
    try:
        import certifi
        context.load_verify_locations(certifi.where())
    except Exception:
        pass
    return context


def _relaxed_context():
    context = ssl.create_default_context()
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE
    return context


class _KeepAlive:
    """One persistent TLS connection to one server, reused for every request."""

    relaxed_hosts = set()

    def __init__(self, url, timeout, proxy=None, verify="auto"):
        parsed = urllib.parse.urlsplit(url)
        self.verify = verify
        self.host = parsed.hostname
        self.port = parsed.port or 443
        self.path = parsed.path or "/"
        self.timeout = timeout
        self.proxy = urllib.parse.urlsplit(proxy) if proxy else None
        self.lock = threading.Lock()
        self.conn = None

    def _connect(self):
        relaxed = self.verify is False or (self.verify == "auto" and self.host in _KeepAlive.relaxed_hosts)
        context = _relaxed_context() if relaxed else _verified_context()
        if self.proxy:
            conn = http.client.HTTPSConnection(self.proxy.hostname, self.proxy.port or 8080,
                                               timeout=self.timeout, context=context)
            conn.set_tunnel(self.host, self.port)
        else:
            conn = http.client.HTTPSConnection(self.host, self.port, timeout=self.timeout, context=context)
        return conn

    def post(self, payload, headers, timeout=None):
        with self.lock:
            for attempt in range(3):
                if self.conn is None:
                    self.conn = self._connect()
                self.conn.timeout = timeout or self.timeout
                if self.conn.sock is not None:
                    self.conn.sock.settimeout(timeout or self.timeout)
                try:
                    self.conn.request("POST", self.path, body=payload, headers=headers)
                    response = self.conn.getresponse()
                    data = response.read()
                    if response.status != 200:
                        raise TransportError("HTTP %s from %s" % (response.status, self.host))
                    return data
                except ssl.SSLCertVerificationError:
                    self.close()
                    if self.verify != "auto" or self.host in _KeepAlive.relaxed_hosts:
                        raise
                    _KeepAlive.relaxed_hosts.add(self.host)
                    logging.getLogger("pyeitaa").warning(
                        "%s: TLS certificate not trusted on this system, continuing over MTProto encryption only",
                        self.host)
                except (http.client.HTTPException, OSError):
                    self.close()
                    if attempt >= 1:
                        raise
            return b""

    def close(self):
        if self.conn is not None:
            try:
                self.conn.close()
            finally:
                self.conn = None


class HttpConnection:
    """
    Pool of keep-alive HTTPS connections. A connection stays open between
    requests, so after the first TLS handshake every call costs one round trip.
    Separate channels (for example "updates") get their own sockets, so a
    polling loop never waits behind a large upload.
    """

    def __init__(self, timeout=30, proxy=None, pools=None, headers=None, retries=3, verify_ssl="auto"):
        self.verify_ssl = verify_ssl
        self.timeout = timeout
        self.retries = retries
        self.proxy = proxy
        self.pools = {k: tuple(v) for k, v in (pools or POOLS).items()}
        self.failed = {k: set() for k in self.pools}
        self.headers = dict(DEFAULT_HEADERS, **(headers or {}))
        self.headers["Connection"] = "keep-alive"
        self._sticky = {}
        self._alive = {}

    def pick(self, pool="client"):
        candidates = [url for url in self.pools[pool] if url not in self.failed[pool]]
        if not candidates:
            self.failed[pool].clear()
            candidates = list(self.pools[pool])
        return random.choice(candidates)

    def _channel(self, pool, channel):
        key = (pool, channel)
        url = self._sticky.get(key)
        if url is None or url in self.failed[pool]:
            url = self.pick(pool)
            self._sticky[key] = url
        alive = self._alive.get((key, url))
        if alive is None:
            alive = self._alive[(key, url)] = _KeepAlive(url, self.timeout, self.proxy, self.verify_ssl)
        return url, alive

    async def send(self, payload, pool="client", channel="main", timeout=None):
        last_error = None
        for _attempt in range(self.retries):
            url, alive = self._channel(pool, channel)
            try:
                data = await asyncio.to_thread(alive.post, payload, self.headers, timeout)
                if not data:
                    raise TransportError("Empty response from %s" % url)
                return data
            except (OSError, TransportError, http.client.HTTPException) as exc:
                last_error = TransportError("%s: %s" % (url, exc))
                alive.close()
                self.failed[pool].add(url)
                self._sticky.pop((pool, channel), None)
        raise last_error

    def close(self):
        for alive in self._alive.values():
            alive.close()
        self._alive.clear()
