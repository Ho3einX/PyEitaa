"""Groups and channels."""
from .. import utils
from ..helpers import TotalList
from ..tl import functions, types


class ChatMethods:

    async def iter_participants(self, entity, limit=None, *, search=""):
        peer = await self.get_input_entity(entity)
        if isinstance(peer, types.InputPeerChat):
            full = await self(functions.messages.GetFullChatRequest(chat_id=peer.chat_id))
            users = {u.id: u for u in full.users}
            for participant in getattr(full.full_chat.participants, "participants", []) or []:
                user = users.get(participant.user_id)
                if user is not None:
                    yield user
            return
        channel = utils.get_input_channel(peer)
        offset = 0
        remaining = float("inf") if limit is None else limit
        while remaining > 0:
            flt = types.ChannelParticipantsSearch(q=search) if search else types.ChannelParticipantsRecent()
            result = await self(functions.channels.GetParticipantsRequest(
                channel=channel, filter=flt, offset=offset, limit=int(min(200, remaining)), hash=0))
            users = getattr(result, "users", None) or []
            if not users:
                return
            for user in users:
                yield user
                remaining -= 1
                if remaining <= 0:
                    return
            offset += len(users)

    async def get_participants(self, entity, limit=None, **kwargs):
        result = TotalList()
        async for user in self.iter_participants(entity, limit, **kwargs):
            result.append(user)
        result.total = len(result)
        return result

    async def join_channel(self, entity):
        return await self(functions.channels.JoinChannelRequest(
            channel=utils.get_input_channel(await self.get_input_entity(entity))))

    async def leave_channel(self, entity):
        return await self(functions.channels.LeaveChannelRequest(
            channel=utils.get_input_channel(await self.get_input_entity(entity))))

    async def join_by_link(self, link):
        invite_hash = link.rstrip("/").rsplit("/", 1)[-1]
        return await self(functions.messages.ImportChatInviteRequest(hash=invite_hash))
