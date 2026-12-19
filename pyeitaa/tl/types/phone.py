"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, register


@register
class PhoneCall(TLObject):
    """
    TL: phone.phoneCall  (0xec82e140)
    Type: phone.PhoneCall

    phone_call: PhoneCall
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0xec82e140
    QUALNAME = 'phone.phoneCall'
    _PARAMS = (
        ('phone_call', 'phone_call', 'PhoneCall'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, phone_call: 'TLObject', users: list):
        self.phone_call = phone_call
        self.users = users


@register
class GroupCall(TLObject):
    """
    TL: phone.groupCall  (0x9e727aad)
    Type: phone.GroupCall

    call: GroupCall
    participants: Vector<GroupCallParticipant>
    participants_next_offset: string
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x9e727aad
    QUALNAME = 'phone.groupCall'
    _PARAMS = (
        ('call', 'call', 'GroupCall'),
        ('participants', 'participants', 'Vector<GroupCallParticipant>'),
        ('participants_next_offset', 'participants_next_offset', 'string'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, call: 'TLObject', participants: list, participants_next_offset: str, chats: list, users: list):
        self.call = call
        self.participants = participants
        self.participants_next_offset = participants_next_offset
        self.chats = chats
        self.users = users


@register
class GroupParticipants(TLObject):
    """
    TL: phone.groupParticipants  (0xf47751b6)
    Type: phone.GroupParticipants

    count: int
    participants: Vector<GroupCallParticipant>
    next_offset: string
    chats: Vector<Chat>
    users: Vector<User>
    version: int
    """
    CONSTRUCTOR_ID = 0xf47751b6
    QUALNAME = 'phone.groupParticipants'
    _PARAMS = (
        ('count', 'count', 'int'),
        ('participants', 'participants', 'Vector<GroupCallParticipant>'),
        ('next_offset', 'next_offset', 'string'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
        ('version', 'version', 'int'),
    )

    def __init__(self, count: int, participants: list, next_offset: str, chats: list, users: list, version: int):
        self.count = count
        self.participants = participants
        self.next_offset = next_offset
        self.chats = chats
        self.users = users
        self.version = version


@register
class JoinAsPeers(TLObject):
    """
    TL: phone.joinAsPeers  (0xafe5623f)
    Type: phone.JoinAsPeers

    peers: Vector<Peer>
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0xafe5623f
    QUALNAME = 'phone.joinAsPeers'
    _PARAMS = (
        ('peers', 'peers', 'Vector<Peer>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, peers: list, chats: list, users: list):
        self.peers = peers
        self.chats = chats
        self.users = users


@register
class ExportedGroupCallInvite(TLObject):
    """
    TL: phone.exportedGroupCallInvite  (0x204bd158)
    Type: phone.ExportedGroupCallInvite

    link: string
    """
    CONSTRUCTOR_ID = 0x204bd158
    QUALNAME = 'phone.exportedGroupCallInvite'
    _PARAMS = (
        ('link', 'link', 'string'),
    )

    def __init__(self, link: str):
        self.link = link
