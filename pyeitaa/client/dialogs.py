"""The chat list."""
from .. import utils
from ..helpers import TotalList
from ..tl import functions, types
from ..tl.custom import Dialog, Message


class DialogMethods:

    async def iter_dialogs(self, limit=None, *, archived=None, ignore_pinned=False):
        remaining = float("inf") if limit is None else limit
        offset_date, offset_id, offset_peer = 0, 0, types.InputPeerEmpty()
        seen = set()
        while remaining > 0:
            result = await self(functions.messages.GetDialogsRequest(
                offset_date=offset_date, offset_id=offset_id, offset_peer=offset_peer,
                limit=int(min(100, remaining)), hash=0, exclude_pinned=ignore_pinned,
                folder_id=None if archived is None else (1 if archived else 0)))
            entities = {utils.get_peer_id(e): e for e in list(result.users) + list(result.chats)}
            messages = {}
            for raw in result.messages:
                if isinstance(raw, types.Message):
                    messages[(utils.get_peer_id(raw.peer_id), raw.id)] = raw
            if not result.dialogs:
                return
            for raw_dialog in result.dialogs:
                peer_id = utils.get_peer_id(raw_dialog.peer)
                if peer_id in seen:
                    continue
                seen.add(peer_id)
                raw_message = messages.get((peer_id, raw_dialog.top_message))
                message = Message(self, raw_message, entities) if raw_message else None
                yield Dialog(self, raw_dialog, entities, message)
                remaining -= 1
                if remaining <= 0:
                    return
            if isinstance(result, types.messages.Dialogs) or len(result.dialogs) < 100:
                return
            last = result.dialogs[-1]
            last_message = messages.get((utils.get_peer_id(last.peer), last.top_message))
            offset_date = last_message.date if last_message else 0
            offset_id = last.top_message
            offset_peer = utils.get_input_peer(entities[utils.get_peer_id(last.peer)])

    async def get_dialogs(self, limit=None, **kwargs):
        dialogs = TotalList()
        async for dialog in self.iter_dialogs(limit, **kwargs):
            dialogs.append(dialog)
        dialogs.total = len(dialogs)
        return dialogs
