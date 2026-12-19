"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, register


@register
class State(TLObject):
    """
    TL: updates.state  (0xa56c2a3e)
    Type: updates.State

    pts: int
    qts: int
    date: int
    seq: int
    unread_count: int
    """
    CONSTRUCTOR_ID = 0xa56c2a3e
    QUALNAME = 'updates.state'
    _PARAMS = (
        ('pts', 'pts', 'int'),
        ('qts', 'qts', 'int'),
        ('date', 'date', 'int'),
        ('seq', 'seq', 'int'),
        ('unread_count', 'unread_count', 'int'),
    )

    def __init__(self, pts: int, qts: int, date: int, seq: int, unread_count: int):
        self.pts = pts
        self.qts = qts
        self.date = date
        self.seq = seq
        self.unread_count = unread_count


@register
class DifferenceEmpty(TLObject):
    """
    TL: updates.differenceEmpty  (0x5d75a138)
    Type: updates.Difference

    date: int
    seq: int
    """
    CONSTRUCTOR_ID = 0x5d75a138
    QUALNAME = 'updates.differenceEmpty'
    _PARAMS = (
        ('date', 'date', 'int'),
        ('seq', 'seq', 'int'),
    )

    def __init__(self, date: int, seq: int):
        self.date = date
        self.seq = seq


@register
class Difference(TLObject):
    """
    TL: updates.difference  (0x00f49ca0)
    Type: updates.Difference

    new_messages: Vector<Message>
    new_encrypted_messages: Vector<EncryptedMessage>
    other_updates: Vector<Update>
    chats: Vector<Chat>
    users: Vector<User>
    state: updates.State
    """
    CONSTRUCTOR_ID = 0x00f49ca0
    QUALNAME = 'updates.difference'
    _PARAMS = (
        ('new_messages', 'new_messages', 'Vector<Message>'),
        ('new_encrypted_messages', 'new_encrypted_messages', 'Vector<EncryptedMessage>'),
        ('other_updates', 'other_updates', 'Vector<Update>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
        ('state', 'state', 'updates.State'),
    )

    def __init__(self, new_messages: list, new_encrypted_messages: list, other_updates: list, chats: list, users: list, state: 'TLObject'):
        self.new_messages = new_messages
        self.new_encrypted_messages = new_encrypted_messages
        self.other_updates = other_updates
        self.chats = chats
        self.users = users
        self.state = state


@register
class DifferenceSlice(TLObject):
    """
    TL: updates.differenceSlice  (0xa8fb1981)
    Type: updates.Difference

    new_messages: Vector<Message>
    new_encrypted_messages: Vector<EncryptedMessage>
    other_updates: Vector<Update>
    chats: Vector<Chat>
    users: Vector<User>
    intermediate_state: updates.State
    """
    CONSTRUCTOR_ID = 0xa8fb1981
    QUALNAME = 'updates.differenceSlice'
    _PARAMS = (
        ('new_messages', 'new_messages', 'Vector<Message>'),
        ('new_encrypted_messages', 'new_encrypted_messages', 'Vector<EncryptedMessage>'),
        ('other_updates', 'other_updates', 'Vector<Update>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
        ('intermediate_state', 'intermediate_state', 'updates.State'),
    )

    def __init__(self, new_messages: list, new_encrypted_messages: list, other_updates: list, chats: list, users: list, intermediate_state: 'TLObject'):
        self.new_messages = new_messages
        self.new_encrypted_messages = new_encrypted_messages
        self.other_updates = other_updates
        self.chats = chats
        self.users = users
        self.intermediate_state = intermediate_state


@register
class DifferenceTooLong(TLObject):
    """
    TL: updates.differenceTooLong  (0x4afe8f6d)
    Type: updates.Difference

    pts: int
    """
    CONSTRUCTOR_ID = 0x4afe8f6d
    QUALNAME = 'updates.differenceTooLong'
    _PARAMS = (
        ('pts', 'pts', 'int'),
    )

    def __init__(self, pts: int):
        self.pts = pts


@register
class ChannelDifferenceEmpty(TLObject):
    """
    TL: updates.channelDifferenceEmpty  (0x3e11affb)
    Type: updates.ChannelDifference

    final: flags.0?true
    pts: int
    timeout: flags.1?int
    """
    CONSTRUCTOR_ID = 0x3e11affb
    QUALNAME = 'updates.channelDifferenceEmpty'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('final', 'final', 'flags.0?true'),
        ('pts', 'pts', 'int'),
        ('timeout', 'timeout', 'flags.1?int'),
    )

    def __init__(self, pts: int, final: bool = None, timeout: int = None):
        self.final = final
        self.pts = pts
        self.timeout = timeout


@register
class ChannelDifferenceTooLong(TLObject):
    """
    TL: updates.channelDifferenceTooLong  (0xa4bcc6fe)
    Type: updates.ChannelDifference

    final: flags.0?true
    timeout: flags.1?int
    dialog: Dialog
    messages: Vector<Message>
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0xa4bcc6fe
    QUALNAME = 'updates.channelDifferenceTooLong'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('final', 'final', 'flags.0?true'),
        ('timeout', 'timeout', 'flags.1?int'),
        ('dialog', 'dialog', 'Dialog'),
        ('messages', 'messages', 'Vector<Message>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, dialog: 'TLObject', messages: list, chats: list, users: list, final: bool = None, timeout: int = None):
        self.final = final
        self.timeout = timeout
        self.dialog = dialog
        self.messages = messages
        self.chats = chats
        self.users = users


@register
class ChannelDifference(TLObject):
    """
    TL: updates.channelDifference  (0x2064674e)
    Type: updates.ChannelDifference

    final: flags.0?true
    pts: int
    timeout: flags.1?int
    new_messages: Vector<Message>
    other_updates: Vector<Update>
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x2064674e
    QUALNAME = 'updates.channelDifference'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('final', 'final', 'flags.0?true'),
        ('pts', 'pts', 'int'),
        ('timeout', 'timeout', 'flags.1?int'),
        ('new_messages', 'new_messages', 'Vector<Message>'),
        ('other_updates', 'other_updates', 'Vector<Update>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, pts: int, new_messages: list, other_updates: list, chats: list, users: list, final: bool = None, timeout: int = None):
        self.final = final
        self.pts = pts
        self.timeout = timeout
        self.new_messages = new_messages
        self.other_updates = other_updates
        self.chats = chats
        self.users = users
