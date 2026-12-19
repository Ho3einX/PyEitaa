"""Sending, editing, deleting, forwarding and reading messages."""
from .. import utils
from ..helpers import TotalList, generate_random_long
from ..tl import functions, types
from ..tl.custom import Message


class MessageMethods:

    async def send_message(self, entity, message="", *, reply_to=None, silent=None, link_preview=True,
                           buttons=None, formatting_entities=None, schedule=None, file=None,
                           background=None, clear_draft=None):
        """Send a text message (or a file when `file` is given). Returns the sent Message."""
        if file is not None:
            return await self.send_file(entity, file, caption=message, reply_to=reply_to, silent=silent)
        peer = await self.get_input_entity(entity)
        if isinstance(reply_to, Message):
            reply_to = reply_to.id
        request = functions.messages.SendMessageRequest(
            peer=peer, message=message, no_webpage=not link_preview, silent=silent,
            reply_to_msg_id=reply_to, entities=formatting_entities, reply_markup=buttons,
            schedule_date=_to_timestamp(schedule), background=background, clear_draft=clear_draft)
        result = await self(request)
        return self._message_from_result(result, request, peer)

    def _message_from_result(self, result, request, peer):
        if isinstance(result, types.UpdateShortSentMessage):
            raw = types.Message(out=result.out, id=result.id, peer_id=utils.get_peer(peer) if not isinstance(
                peer, types.InputPeerSelf) else types.PeerUser(user_id=self._self_id or 0),
                from_id=types.PeerUser(user_id=self._self_id or 0), date=result.date,
                message=getattr(request, "message", ""), media=result.media, entities=result.entities)
            return Message(self, raw, self._entity_cache)
        random_id = getattr(request, "random_id", None)
        updates = getattr(result, "updates", None) or ([result.update] if hasattr(result, "update") else [])
        wanted = None
        for update in updates:
            if isinstance(update, types.UpdateMessageID) and update.random_id == random_id:
                wanted = update.id
        for update in updates:
            message = getattr(update, "message", None)
            if isinstance(message, types.Message) and (wanted is None or message.id == wanted):
                return Message(self, message, self._entity_cache)
        return result

    async def edit_message(self, entity, message_id, text=None, *, link_preview=True, formatting_entities=None,
                           buttons=None, file=None):
        peer = await self.get_input_entity(entity)
        if isinstance(message_id, Message):
            message_id = message_id.id
        media = await self._file_to_media(file) if file is not None else None
        result = await self(functions.messages.EditMessageRequest(
            peer=peer, id=message_id, message=text, no_webpage=not link_preview, entities=formatting_entities,
            reply_markup=buttons, media=media))
        return self._message_from_result(result, None, peer)

    async def delete_messages(self, entity, message_ids, *, revoke=True):
        if not isinstance(message_ids, (list, tuple)):
            message_ids = [message_ids]
        message_ids = [m.id if isinstance(m, Message) else int(m) for m in message_ids]
        peer = await self.get_input_entity(entity) if entity is not None else None
        if isinstance(peer, types.InputPeerChannel):
            return [await self(functions.channels.DeleteMessagesRequest(
                channel=utils.get_input_channel(peer), id=batch)) for batch in utils.chunks(message_ids, 100)]
        return [await self(functions.messages.DeleteMessagesRequest(id=batch, revoke=revoke))
                for batch in utils.chunks(message_ids, 100)]

    async def forward_messages(self, entity, messages, from_peer, *, silent=None, drop_author=None):
        if not isinstance(messages, (list, tuple)):
            messages = [messages]
        ids = [m.id if isinstance(m, Message) else int(m) for m in messages]
        result = await self(functions.messages.ForwardMessagesRequest(
            from_peer=await self.get_input_entity(from_peer), id=ids,
            random_id=[generate_random_long() for _ in ids], to_peer=await self.get_input_entity(entity),
            silent=silent, drop_author=drop_author))
        sent = [Message(self, u.message, self._entity_cache) for u in getattr(result, "updates", [])
                if isinstance(getattr(u, "message", None), types.Message)]
        return sent

    async def iter_messages(self, entity, limit=None, *, offset_id=0, offset_date=None, add_offset=0,
                            max_id=0, min_id=0, search=None, reverse=False, from_user=None):
        """Async generator over the history of a chat, newest first (or oldest first with reverse=True)."""
        peer = await self.get_input_entity(entity)
        remaining = float("inf") if limit is None else limit
        batch_size = 100
        while remaining > 0:
            count = int(min(batch_size, remaining))
            if search is not None or from_user is not None:
                request = functions.messages.SearchRequest(
                    peer=peer, q=search or "", filter=types.InputMessagesFilterEmpty(),
                    from_id=await self.get_input_entity(from_user) if from_user else None, min_date=0,
                    max_date=_to_timestamp(offset_date) or 0, offset_id=offset_id,
                    add_offset=add_offset - (count if reverse else 0), limit=count, max_id=max_id,
                    min_id=min_id, hash=0)
            else:
                request = functions.messages.GetHistoryRequest(
                    peer=peer, offset_id=offset_id, offset_date=_to_timestamp(offset_date) or 0,
                    add_offset=add_offset - (count if reverse else 0), limit=count, max_id=max_id,
                    min_id=min_id, hash=0)
            result = await self(request)
            messages = [m for m in getattr(result, "messages", []) or [] if not isinstance(m, types.MessageEmpty)]
            if not messages:
                return
            if reverse:
                messages.reverse()
            for raw in messages:
                yield Message(self, raw, self._entity_cache)
                remaining -= 1
                if remaining <= 0:
                    return
            offset_id = messages[-1].id if not reverse else messages[-1].id + 1
            add_offset = 0
            if len(messages) < count:
                return

    async def get_messages(self, entity, limit=None, *, ids=None, **kwargs):
        """List version of iter_messages, or fetch specific messages with ids=."""
        if ids is not None:
            single = not isinstance(ids, (list, tuple))
            id_list = [ids] if single else list(ids)
            peer = await self.get_input_entity(entity)
            wanted = [types.InputMessageID(id=i) for i in id_list]
            if isinstance(peer, types.InputPeerChannel):
                result = await self(functions.channels.GetMessagesRequest(
                    channel=utils.get_input_channel(peer), id=wanted))
            else:
                result = await self(functions.messages.GetMessagesRequest(id=wanted))
            found = [Message(self, m, self._entity_cache) if not isinstance(m, types.MessageEmpty) else None
                     for m in result.messages]
            return found[0] if single else found
        result = TotalList()
        async for message in self.iter_messages(entity, limit if limit is not None else 1, **kwargs):
            result.append(message)
        return result

    async def send_read_acknowledge(self, entity, message=None, *, max_id=None):
        peer = await self.get_input_entity(entity)
        if max_id is None:
            max_id = message.id if isinstance(message, Message) else (message or 0)
        if isinstance(peer, types.InputPeerChannel):
            return await self(functions.channels.ReadHistoryRequest(channel=utils.get_input_channel(peer),
                                                                    max_id=max_id))
        return await self(functions.messages.ReadHistoryRequest(peer=peer, max_id=max_id))

    async def pin_message(self, entity, message, *, notify=False, pm_oneside=False):
        return await self(functions.messages.UpdatePinnedMessageRequest(
            peer=await self.get_input_entity(entity), id=getattr(message, "id", message), silent=not notify,
            pm_oneside=pm_oneside))

    async def unpin_message(self, entity, message):
        return await self(functions.messages.UpdatePinnedMessageRequest(
            peer=await self.get_input_entity(entity), id=getattr(message, "id", message), unpin=True))

    async def send_typing(self, entity, action=None):
        return await self(functions.messages.SetTypingRequest(
            peer=await self.get_input_entity(entity), action=action or types.SendMessageTypingAction()))


def _to_timestamp(value):
    if value is None:
        return None
    if hasattr(value, "timestamp"):
        return int(value.timestamp())
    return int(value)
