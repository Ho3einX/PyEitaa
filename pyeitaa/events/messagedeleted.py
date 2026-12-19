"""MessageDeleted: fires when messages are deleted."""
from .common import EventBuilder, EventCommon
from ..tl import types


class MessageDeleted(EventBuilder):
    @classmethod
    def build(cls, update, others=None, self_id=None):
        if isinstance(update, types.UpdateDeleteMessages):
            return cls.Event(update.messages, None)
        if isinstance(update, types.UpdateDeleteChannelMessages):
            return cls.Event(update.messages, types.PeerChannel(channel_id=update.channel_id))
        return None

    class Event(EventCommon):
        def __init__(self, deleted_ids, peer):
            super().__init__(chat_peer=peer)
            self.deleted_ids = list(deleted_ids)
            self.deleted_id = self.deleted_ids[0] if self.deleted_ids else None

        def __repr__(self):
            return "MessageDeleted.Event(chat_id=%s, ids=%s)" % (self.chat_id, self.deleted_ids)
