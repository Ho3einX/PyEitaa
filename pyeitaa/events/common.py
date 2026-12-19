"""Base classes shared by every event type."""
import abc
import re


class StopPropagation(Exception):
    """Raise inside a handler to stop the remaining handlers from running for this update."""


class EventBuilder(abc.ABC):
    """
    Decides whether an update is interesting and, if so, builds the event object.

    chats       restrict to these chats (ids, usernames or entities)
    blacklist_chats  invert the chats filter
    func        extra predicate called with the built event
    """

    def __init__(self, chats=None, *, blacklist_chats=False, func=None):
        self.chats = chats
        self.blacklist_chats = blacklist_chats
        self.func = func
        self._resolved_chats = None

    @classmethod
    @abc.abstractmethod
    def build(cls, update, others=None, self_id=None):
        raise NotImplementedError

    async def resolve(self, client):
        if self.chats is None or self._resolved_chats is not None:
            return
        chats = self.chats if isinstance(self.chats, (list, tuple, set)) else [self.chats]
        resolved = set()
        for chat in chats:
            if isinstance(chat, int):
                resolved.add(chat)
            else:
                resolved.add(await client.get_peer_id(chat))
        self._resolved_chats = resolved

    def filter(self, event):
        if self._resolved_chats is not None:
            inside = getattr(event, "chat_id", None) in self._resolved_chats
            if inside == self.blacklist_chats:
                return False
        if self.func is not None:
            return bool(self.func(event))
        return True


class EventCommon:
    """Attributes and shortcuts available on every event."""

    def __init__(self, chat_peer=None, msg_id=None, broadcast=None):
        self._client = None
        self._chat_peer = chat_peer
        self._message_id = msg_id
        self._entities = {}
        self.original_update = None

    def _set_client(self, client):
        self._client = client

    @property
    def client(self):
        return self._client

    @property
    def chat_id(self):
        from ..utils import get_peer_id
        return get_peer_id(self._chat_peer) if self._chat_peer is not None else None

    async def get_chat(self):
        return await self._client.get_entity(self.chat_id)

    async def get_input_chat(self):
        return await self._client.get_input_entity(self.chat_id)

    def stringify(self):
        return repr(self)


def compile_pattern(pattern):
    if pattern is None:
        return None
    if isinstance(pattern, str):
        return re.compile(pattern).match
    if hasattr(pattern, "match"):
        return pattern.match
    if callable(pattern):
        return pattern
    raise TypeError("pattern must be a string, a compiled regex or a callable")
