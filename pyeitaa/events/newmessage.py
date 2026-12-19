"""NewMessage: fires for every new message in any chat."""
from .common import EventBuilder, EventCommon, compile_pattern
from ..tl import types


class NewMessage(EventBuilder):
    """
    incoming / outgoing   only messages received or sent by you
    from_users            only messages sent by these users
    pattern               regex (string or compiled) or callable matched on the text
    forwards              True for only forwarded messages, False to skip them
    """

    def __init__(self, chats=None, *, blacklist_chats=False, func=None, incoming=None, outgoing=None,
                 from_users=None, forwards=None, pattern=None):
        if incoming and outgoing:
            incoming = outgoing = None
        elif incoming is not None and outgoing is None:
            outgoing = not incoming
        elif outgoing is not None and incoming is None:
            incoming = not outgoing
        super().__init__(chats, blacklist_chats=blacklist_chats, func=func)
        self.incoming = incoming
        self.outgoing = outgoing
        self.from_users = from_users
        self.forwards = forwards
        self.pattern = compile_pattern(pattern)
        self._resolved_users = None

    async def resolve(self, client):
        await super().resolve(client)
        if self.from_users is not None and self._resolved_users is None:
            users = self.from_users if isinstance(self.from_users, (list, tuple, set)) else [self.from_users]
            self._resolved_users = {u if isinstance(u, int) else await client.get_peer_id(u) for u in users}

    @classmethod
    def build(cls, update, others=None, self_id=None):
        if isinstance(update, (types.UpdateNewMessage, types.UpdateNewChannelMessage)):
            if not isinstance(update.message, types.Message):
                return None
            return cls.Event(update.message)
        if isinstance(update, types.UpdateShortMessage):
            peer = types.PeerUser(user_id=update.user_id)
            sender = types.PeerUser(user_id=self_id if update.out else update.user_id)
            raw = types.Message(out=update.out, mentioned=update.mentioned, media_unread=update.media_unread,
                                silent=update.silent, id=update.id, from_id=sender, peer_id=peer,
                                fwd_from=update.fwd_from, via_bot_id=update.via_bot_id, reply_to=update.reply_to,
                                date=update.date, message=update.message, entities=update.entities,
                                ttl_period=update.ttl_period)
            return cls.Event(raw)
        if isinstance(update, types.UpdateShortChatMessage):
            raw = types.Message(out=update.out, mentioned=update.mentioned, media_unread=update.media_unread,
                                silent=update.silent, id=update.id, from_id=types.PeerUser(user_id=update.from_id),
                                peer_id=types.PeerChat(chat_id=update.chat_id), fwd_from=update.fwd_from,
                                via_bot_id=update.via_bot_id, reply_to=update.reply_to, date=update.date,
                                message=update.message, entities=update.entities, ttl_period=update.ttl_period)
            return cls.Event(raw)
        return None

    def filter(self, event):
        raw = event.message.raw
        if self.incoming and raw.out:
            return False
        if self.outgoing and not raw.out:
            return False
        if self.forwards is not None and bool(raw.fwd_from) != self.forwards:
            return False
        if self._resolved_users is not None and event.sender_id not in self._resolved_users:
            return False
        if self.pattern is not None:
            match = self.pattern(raw.message or "")
            if not match:
                return False
            event.pattern_match = match
        return super().filter(event)

    class Event(EventCommon):
        def __init__(self, message):
            super().__init__(chat_peer=message.peer_id, msg_id=message.id)
            self._raw_message = message
            self.message = None
            self.pattern_match = None

        def _set_client(self, client):
            super()._set_client(client)
            from ..tl.custom import Message
            self.message = Message(client, self._raw_message, self._entities)

        def __getattr__(self, item):
            if item in ("message", "_raw_message"):
                raise AttributeError(item)
            return getattr(self.message, item)

        @property
        def chat_id(self):
            return self.message.chat_id

        @property
        def sender_id(self):
            return self.message.sender_id

        @property
        def text(self):
            return self.message.text

        raw_text = text

        @property
        def out(self):
            return bool(self._raw_message.out)

        async def respond(self, *args, **kwargs):
            return await self.message.respond(*args, **kwargs)

        async def reply(self, *args, **kwargs):
            return await self.message.reply(*args, **kwargs)

        async def edit(self, *args, **kwargs):
            return await self.message.edit(*args, **kwargs)

        async def delete(self, *args, **kwargs):
            return await self.message.delete(*args, **kwargs)

        async def get_sender(self):
            return await self.message.get_sender()

        def __repr__(self):
            return "NewMessage.Event(%r)" % (self.message,)
