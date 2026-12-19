"""High level wrapper around a dialog (a chat in the chat list)."""
from ...utils import get_display_name, get_peer_id, get_input_peer
from .. import types


class Dialog:
    def __init__(self, client, dialog, entities, message):
        self._client = client
        self.dialog = dialog
        self.entity = entities.get(get_peer_id(dialog.peer))
        self.message = message
        self.id = get_peer_id(dialog.peer)
        self.name = get_display_name(self.entity) if self.entity else str(self.id)
        self.title = self.name
        self.unread_count = getattr(dialog, "unread_count", 0)
        self.pinned = bool(getattr(dialog, "pinned", False))
        self.is_user = isinstance(self.entity, types.User)
        self.is_group = isinstance(self.entity, types.Chat) or bool(
            isinstance(self.entity, types.Channel) and self.entity.megagroup)
        self.is_channel = isinstance(self.entity, types.Channel)

    @property
    def input_entity(self):
        return get_input_peer(self.entity)

    async def send_message(self, *args, **kwargs):
        return await self._client.send_message(self.input_entity, *args, **kwargs)

    def __repr__(self):
        return "Dialog(id=%s, name=%r, unread=%s)" % (self.id, self.name, self.unread_count)
