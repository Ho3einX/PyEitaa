"""MessageRead: fires when messages are read (inbox or outbox)."""
from .common import EventBuilder, EventCommon
from ..tl import types


class MessageRead(EventBuilder):
    def __init__(self, chats=None, *, blacklist_chats=False, func=None, inbox=False):
        super().__init__(chats, blacklist_chats=blacklist_chats, func=func)
        self.inbox = inbox

    @classmethod
    def build(cls, update, others=None, self_id=None):
        if isinstance(update, types.UpdateReadHistoryInbox):
            return cls.Event(update.peer, update.max_id, False)
        if isinstance(update, types.UpdateReadHistoryOutbox):
            return cls.Event(update.peer, update.max_id, True)
        if isinstance(update, types.UpdateReadChannelInbox):
            return cls.Event(types.PeerChannel(channel_id=update.channel_id), update.max_id, False)
        if isinstance(update, types.UpdateReadChannelOutbox):
            return cls.Event(types.PeerChannel(channel_id=update.channel_id), update.max_id, True)
        return None

    def filter(self, event):
        if self.inbox == event.outbox:
            return False
        return super().filter(event)

    class Event(EventCommon):
        def __init__(self, peer, max_id, outbox):
            super().__init__(chat_peer=peer)
            self.max_id = max_id
            self.outbox = outbox
            self.inbox = not outbox

        def is_read(self, message_id):
            return message_id <= self.max_id

        def __repr__(self):
            return "MessageRead.Event(chat_id=%s, max_id=%s, outbox=%s)" % (self.chat_id, self.max_id, self.outbox)
