"""UserUpdate: online status and typing actions."""
from .common import EventBuilder, EventCommon
from ..tl import types


class UserUpdate(EventBuilder):
    @classmethod
    def build(cls, update, others=None, self_id=None):
        if isinstance(update, types.UpdateUserStatus):
            return cls.Event(types.PeerUser(user_id=update.user_id), status=update.status)
        if isinstance(update, types.UpdateUserTyping):
            return cls.Event(types.PeerUser(user_id=update.user_id), action=update.action)
        if isinstance(update, types.UpdateChatUserTyping):
            return cls.Event(types.PeerChat(chat_id=update.chat_id), action=update.action,
                             user_peer=update.from_id)
        return None

    class Event(EventCommon):
        def __init__(self, peer, status=None, action=None, user_peer=None):
            super().__init__(chat_peer=peer)
            self.status = status
            self.action = action
            self.user_peer = user_peer or peer
            self.online = isinstance(status, types.UserStatusOnline)
            self.typing = isinstance(action, types.SendMessageTypingAction)

        @property
        def user_id(self):
            from ..utils import get_peer_id
            return get_peer_id(self.user_peer)

        def __repr__(self):
            return "UserUpdate.Event(user_id=%s, status=%s, action=%s)" % (
                self.user_id, type(self.status).__name__ if self.status else None,
                type(self.action).__name__ if self.action else None)
