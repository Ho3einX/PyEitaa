"""Session that can be exported to and imported from a single string."""
import base64
import json

from .memory import MemorySession

PREFIX = "1"


class StringSession(MemorySession):
    def __init__(self, string=None):
        super().__init__()
        if string:
            if not string.startswith(PREFIX):
                raise ValueError("Unknown string session version")
            data = json.loads(base64.urlsafe_b64decode(string[1:].encode()).decode())
            self._token = data.get("t", "")
            self._imei = data.get("i", "")

    def save(self):
        raw = json.dumps({"t": self._token, "i": self._imei}).encode()
        return PREFIX + base64.urlsafe_b64encode(raw).decode()

    @staticmethod
    def encode(token, imei):
        session = StringSession()
        session._token, session._imei = token, imei
        return session.save()
