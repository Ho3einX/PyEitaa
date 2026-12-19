"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, register


@register
class ChannelParticipants(TLObject):
    """
    TL: channels.channelParticipants  (0x9ab0feaf)
    Type: channels.ChannelParticipants

    count: int
    participants: Vector<ChannelParticipant>
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x9ab0feaf
    QUALNAME = 'channels.channelParticipants'
    _PARAMS = (
        ('count', 'count', 'int'),
        ('participants', 'participants', 'Vector<ChannelParticipant>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, count: int, participants: list, chats: list, users: list):
        self.count = count
        self.participants = participants
        self.chats = chats
        self.users = users


@register
class ChannelParticipantsNotModified(TLObject):
    """
    TL: channels.channelParticipantsNotModified  (0xf0173fe9)
    Type: channels.ChannelParticipants
    """
    CONSTRUCTOR_ID = 0xf0173fe9
    QUALNAME = 'channels.channelParticipantsNotModified'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class ChannelParticipant(TLObject):
    """
    TL: channels.channelParticipant  (0xdfb80317)
    Type: channels.ChannelParticipant

    participant: ChannelParticipant
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0xdfb80317
    QUALNAME = 'channels.channelParticipant'
    _PARAMS = (
        ('participant', 'participant', 'ChannelParticipant'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, participant: 'TLObject', chats: list, users: list):
        self.participant = participant
        self.chats = chats
        self.users = users


@register
class AdminLogResults(TLObject):
    """
    TL: channels.adminLogResults  (0xed8af74d)
    Type: channels.AdminLogResults

    events: Vector<ChannelAdminLogEvent>
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0xed8af74d
    QUALNAME = 'channels.adminLogResults'
    _PARAMS = (
        ('events', 'events', 'Vector<ChannelAdminLogEvent>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, events: list, chats: list, users: list):
        self.events = events
        self.chats = chats
        self.users = users
