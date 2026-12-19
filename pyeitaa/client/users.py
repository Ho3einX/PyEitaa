"""Resolving users, chats and channels."""
from .. import errors, utils
from ..tl import functions, types


class UserMethods:

    async def get_me(self, input_peer=False):
        if self._self_user is None or not input_peer:
            result = await self(functions.users.GetUsersRequest(id=[types.InputUserSelf()]))
            if result:
                self._self_user = result[0]
                self._self_id = result[0].id
        if input_peer:
            return types.InputPeerUser(user_id=self._self_id, access_hash=self._self_user.access_hash or 0)
        return self._self_user

    async def get_entity(self, entity):
        """Returns the full User, Chat or Channel for an id, username, phone, link or input peer."""
        if isinstance(entity, (types.User, types.Chat, types.Channel)):
            return entity
        if isinstance(entity, (list, tuple)):
            return [await self.get_entity(e) for e in entity]
        if isinstance(entity, str):
            if entity in ("me", "self"):
                return await self.get_me()
            phone = utils.parse_phone(entity)
            if phone and len(phone) > 7:
                row = self.session.get_entity_rows_by_phone(phone)
                if row:
                    return await self.get_entity(row[0] if row[1] == "user" else utils.get_peer_id(
                        types.PeerChannel(channel_id=row[0])))
                result = await self(functions.contacts.GetContactsRequest(hash=0))
                for user in getattr(result, "users", []) or []:
                    if user.phone == phone:
                        return user
                raise ValueError("No user has %s as phone number" % entity)
            username = utils.parse_username(entity)
            if username is None:
                raise ValueError("Cannot find any entity corresponding to %r" % entity)
            result = await self(functions.contacts.ResolveUsernameRequest(username=username))
            peer_id = utils.get_peer_id(result.peer)
            return self._entity_cache.get(peer_id) or await self.get_entity(peer_id)
        input_peer = await self.get_input_entity(entity)
        if isinstance(input_peer, types.InputPeerSelf):
            return await self.get_me()
        if isinstance(input_peer, types.InputPeerUser):
            users = await self(functions.users.GetUsersRequest(id=[utils.get_input_user(input_peer)]))
            return users[0]
        if isinstance(input_peer, types.InputPeerChat):
            result = await self(functions.messages.GetChatsRequest(id=[input_peer.chat_id]))
            return result.chats[0]
        if isinstance(input_peer, types.InputPeerChannel):
            result = await self(functions.channels.GetChannelsRequest(id=[utils.get_input_channel(input_peer)]))
            return result.chats[0]
        raise ValueError("Cannot find any entity corresponding to %r" % entity)

    async def get_input_entity(self, peer):
        """Turns anything that identifies a chat into the matching InputPeer, using the session cache."""
        try:
            return utils.get_input_peer(peer)
        except TypeError:
            pass
        if peer in ("me", "self"):
            return types.InputPeerSelf()
        if isinstance(peer, (types.PeerUser, types.PeerChat, types.PeerChannel)):
            peer = utils.get_peer_id(peer)
        if isinstance(peer, int):
            cached = self._entity_cache.get(peer)
            if cached is not None:
                return utils.get_input_peer(cached)
            real_id, kind = utils.resolve_id(peer)
            if kind is types.PeerChat:
                return types.InputPeerChat(chat_id=real_id)
            row = self.session.get_entity_rows_by_id(
                real_id, "channel" if kind is types.PeerChannel else "user")
            if row:
                if row[1] == "channel":
                    return types.InputPeerChannel(channel_id=row[0], access_hash=row[2])
                return types.InputPeerUser(user_id=row[0], access_hash=row[2])
            raise ValueError("Could not find the input entity for %s. Get it once through a dialog, "
                             "a message or its username first." % peer)
        if isinstance(peer, str):
            username = utils.parse_username(peer)
            if username:
                row = self.session.get_entity_rows_by_username(username)
                if row:
                    if row[1] == "channel":
                        return types.InputPeerChannel(channel_id=row[0], access_hash=row[2])
                    return types.InputPeerUser(user_id=row[0], access_hash=row[2])
            return utils.get_input_peer(await self.get_entity(peer))
        raise ValueError("Cannot turn %r into an input entity" % (peer,))

    async def get_peer_id(self, peer, add_mark=True):
        if isinstance(peer, int):
            return peer
        if peer in ("me", "self"):
            await self.get_me()
            return self._self_id
        input_peer = await self.get_input_entity(peer)
        if isinstance(input_peer, types.InputPeerSelf):
            await self.get_me()
            return self._self_id
        return utils.get_peer_id(input_peer, add_mark)

    async def get_full_user(self, user="me"):
        return await self(functions.users.GetFullUserRequest(id=utils.get_input_user(
            await self.get_input_entity(user))))
