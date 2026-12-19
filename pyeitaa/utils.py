"""Conversions between entities, peers and their input forms."""
import mimetypes
import os
import re

from .tl import types

USERNAME_RE = re.compile(r"^@?([a-zA-Z][\w\d]{2,31})$")
LINK_RE = re.compile(r"^(?:https?://)?(?:www\.)?eitaa\.com/(?:joinchat/)?([\w\d_]+)/?$")


def parse_phone(phone):
    if isinstance(phone, int):
        return str(phone)
    digits = re.sub(r"[+()\s-]", "", str(phone))
    return digits if digits.isdigit() else None


def parse_username(text):
    text = text.strip()
    match = LINK_RE.match(text) or USERNAME_RE.match(text)
    return match.group(1) if match else None


def get_display_name(entity):
    if isinstance(entity, types.User):
        return " ".join(p for p in (entity.first_name, entity.last_name) if p) or ""
    return getattr(entity, "title", None) or ""


def get_peer(entity):
    if isinstance(entity, (types.PeerUser, types.PeerChat, types.PeerChannel)):
        return entity
    if isinstance(entity, (types.User, types.UserEmpty)):
        return types.PeerUser(user_id=entity.id)
    if isinstance(entity, (types.Chat, types.ChatForbidden, types.ChatEmpty)):
        return types.PeerChat(chat_id=entity.id)
    if isinstance(entity, (types.Channel, types.ChannelForbidden)):
        return types.PeerChannel(channel_id=entity.id)
    if isinstance(entity, types.InputPeerUser):
        return types.PeerUser(user_id=entity.user_id)
    if isinstance(entity, types.InputPeerChat):
        return types.PeerChat(chat_id=entity.chat_id)
    if isinstance(entity, types.InputPeerChannel):
        return types.PeerChannel(channel_id=entity.channel_id)
    raise TypeError("Cannot get a peer from %r" % type(entity).__name__)


def get_peer_id(peer, add_mark=True):
    """Marked id: users are positive, chats are negative, channels are -100xxxxxxxxxx."""
    if isinstance(peer, int):
        return peer
    peer = get_peer(peer)
    if isinstance(peer, types.PeerUser):
        return peer.user_id
    if isinstance(peer, types.PeerChat):
        return -peer.chat_id if add_mark else peer.chat_id
    return -(1000000000000 + peer.channel_id) if add_mark else peer.channel_id


def resolve_id(marked_id):
    """Inverse of get_peer_id: returns (real_id, peer_class)."""
    if marked_id >= 0:
        return marked_id, types.PeerUser
    text = str(-marked_id)
    if text.startswith("100") and len(text) > 12:
        return int(text[3:]), types.PeerChannel
    return -marked_id, types.PeerChat


def get_input_peer(entity, allow_self=True):
    if isinstance(entity, (types.InputPeerUser, types.InputPeerChat, types.InputPeerChannel,
                           types.InputPeerSelf, types.InputPeerEmpty)):
        return entity
    if isinstance(entity, types.User):
        if entity.is_self and allow_self:
            return types.InputPeerSelf()
        return types.InputPeerUser(user_id=entity.id, access_hash=entity.access_hash or 0)
    if isinstance(entity, (types.Chat, types.ChatForbidden, types.ChatEmpty)):
        return types.InputPeerChat(chat_id=entity.id)
    if isinstance(entity, (types.Channel, types.ChannelForbidden)):
        return types.InputPeerChannel(channel_id=entity.id, access_hash=entity.access_hash or 0)
    if isinstance(entity, types.InputUser):
        return types.InputPeerUser(user_id=entity.user_id, access_hash=entity.access_hash)
    if isinstance(entity, types.InputUserSelf):
        return types.InputPeerSelf()
    if isinstance(entity, types.InputChannel):
        return types.InputPeerChannel(channel_id=entity.channel_id, access_hash=entity.access_hash)
    if isinstance(entity, types.PeerChat):
        return types.InputPeerChat(chat_id=entity.chat_id)
    raise TypeError("Cannot cast %s to an input peer" % type(entity).__name__)


def get_input_user(entity):
    if isinstance(entity, (types.InputUser, types.InputUserSelf)):
        return entity
    peer = get_input_peer(entity)
    if isinstance(peer, types.InputPeerSelf):
        return types.InputUserSelf()
    if isinstance(peer, types.InputPeerUser):
        return types.InputUser(user_id=peer.user_id, access_hash=peer.access_hash)
    raise TypeError("%s is not a user" % type(entity).__name__)


def get_input_channel(entity):
    if isinstance(entity, types.InputChannel):
        return entity
    peer = get_input_peer(entity)
    if isinstance(peer, types.InputPeerChannel):
        return types.InputChannel(channel_id=peer.channel_id, access_hash=peer.access_hash)
    raise TypeError("%s is not a channel" % type(entity).__name__)


def is_image(path):
    return (mimetypes.guess_type(str(path))[0] or "").startswith("image/")


def get_attributes(path, file_name=None):
    name = file_name or os.path.basename(str(path))
    mime = mimetypes.guess_type(name)[0] or "application/octet-stream"
    return [types.DocumentAttributeFilename(file_name=name)], mime


def chunks(iterable, size):
    batch = []
    for item in iterable:
        batch.append(item)
        if len(batch) == size:
            yield batch
            batch = []
    if batch:
        yield batch
