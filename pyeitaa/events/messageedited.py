"""MessageEdited: fires when a message is edited."""
from .newmessage import NewMessage
from ..tl import types


class MessageEdited(NewMessage):
    @classmethod
    def build(cls, update, others=None, self_id=None):
        if isinstance(update, (types.UpdateEditMessage, types.UpdateEditChannelMessage)):
            if isinstance(update.message, types.Message):
                return cls.Event(update.message)
        return None

    class Event(NewMessage.Event):
        def __repr__(self):
            return "MessageEdited.Event(%r)" % (self.message,)
