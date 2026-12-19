"""High level wrapper around a raw Message with convenient shortcuts."""
import datetime

from .. import types


class Message:
    """
    Wraps types.Message / types.MessageService.

        await message.reply("hi")
        await message.respond("hi")
        await message.edit("new text")
        await message.delete()
        await message.forward_to("me")
        path = await message.download_media()
    """

    def __init__(self, client, raw, entities=None):
        self._client = client
        self.raw = raw
        self._entities = entities or {}

    def __getattr__(self, name):
        return getattr(self.raw, name)

    @property
    def client(self):
        return self._client

    @property
    def text(self):
        return getattr(self.raw, "message", None) or ""

    raw_text = text

    @property
    def is_private(self):
        return isinstance(self.raw.peer_id, types.PeerUser)

    @property
    def is_group(self):
        if isinstance(self.raw.peer_id, types.PeerChat):
            return True
        chat = self.chat
        return bool(isinstance(chat, types.Channel) and chat.megagroup)

    @property
    def is_channel(self):
        return isinstance(self.raw.peer_id, types.PeerChannel)

    @property
    def chat_id(self):
        from ...utils import get_peer_id
        peer = self.raw.peer_id
        if isinstance(peer, types.PeerUser) and not self.raw.out and self.raw.from_id is None:
            return peer.user_id
        return get_peer_id(peer)

    @property
    def sender_id(self):
        from ...utils import get_peer_id
        if self.raw.from_id is not None:
            return get_peer_id(self.raw.from_id)
        if isinstance(self.raw.peer_id, types.PeerUser):
            return self._client._self_id if self.raw.out else self.raw.peer_id.user_id
        return get_peer_id(self.raw.peer_id)

    @property
    def chat(self):
        return self._entities.get(self.chat_id)

    @property
    def sender(self):
        return self._entities.get(self.sender_id)

    async def get_chat(self):
        return self.chat or await self._client.get_entity(self.chat_id)

    async def get_sender(self):
        return self.sender or await self._client.get_entity(self.sender_id)

    async def get_input_chat(self):
        return await self._client.get_input_entity(self.chat_id)

    @property
    def date(self):
        return datetime.datetime.fromtimestamp(self.raw.date, tz=datetime.timezone.utc)

    @property
    def reply_to_msg_id(self):
        header = getattr(self.raw, "reply_to", None)
        return getattr(header, "reply_to_msg_id", None)

    @property
    def is_reply(self):
        return self.reply_to_msg_id is not None

    @property
    def media(self):
        return getattr(self.raw, "media", None)

    @property
    def photo(self):
        media = self.media
        return media.photo if isinstance(media, types.MessageMediaPhoto) else None

    @property
    def document(self):
        media = self.media
        return media.document if isinstance(media, types.MessageMediaDocument) else None

    @property
    def file_name(self):
        document = self.document
        for attribute in getattr(document, "attributes", None) or ():
            if isinstance(attribute, types.DocumentAttributeFilename):
                return attribute.file_name
        return None

    async def respond(self, *args, **kwargs):
        return await self._client.send_message(await self.get_input_chat(), *args, **kwargs)

    async def reply(self, *args, **kwargs):
        kwargs["reply_to"] = self.raw.id
        return await self._client.send_message(await self.get_input_chat(), *args, **kwargs)

    async def edit(self, text, **kwargs):
        return await self._client.edit_message(await self.get_input_chat(), self.raw.id, text, **kwargs)

    async def delete(self, revoke=True):
        return await self._client.delete_messages(await self.get_input_chat(), [self.raw.id], revoke=revoke)

    async def forward_to(self, entity):
        return await self._client.forward_messages(entity, [self.raw.id], await self.get_input_chat())

    async def get_reply_message(self):
        if self.reply_to_msg_id is None:
            return None
        found = await self._client.get_messages(await self.get_input_chat(), ids=self.reply_to_msg_id)
        return found

    async def mark_read(self):
        return await self._client.send_read_acknowledge(await self.get_input_chat(), max_id=self.raw.id)

    async def pin(self, notify=False):
        return await self._client.pin_message(await self.get_input_chat(), self.raw.id, notify=notify)

    async def download_media(self, file=None, progress_callback=None):
        return await self._client.download_media(self, file, progress_callback=progress_callback)

    def to_dict(self):
        return self.raw.to_dict()

    def stringify(self):
        return self.raw.stringify()

    def __repr__(self):
        return "Message(id=%s, chat_id=%s, text=%r)" % (self.raw.id, self.chat_id, self.text[:50])
