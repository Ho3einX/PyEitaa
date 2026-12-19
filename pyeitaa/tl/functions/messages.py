"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, TLRequest, register
from ...helpers import generate_random_long


@register
class GetMessagesRequest(TLRequest):
    """
    TL: messages.getMessages  (0x63c66506)
    Returns: messages.Messages

    id: Vector<InputMessage>
    """
    CONSTRUCTOR_ID = 0x63c66506
    QUALNAME = 'messages.getMessages'
    _PARAMS = (
        ('id', 'id', 'Vector<InputMessage>'),
    )
    _RESULT = 'messages.Messages'

    def __init__(self, id: list):
        self.id = id


@register
class GetDialogsRequest(TLRequest):
    """
    TL: messages.getDialogs  (0xa0f4cb4f)
    Returns: messages.Dialogs

    exclude_pinned: flags.0?true
    folder_id: flags.1?int
    offset_date: int
    offset_id: int
    offset_peer: InputPeer
    limit: int
    hash: long
    """
    CONSTRUCTOR_ID = 0xa0f4cb4f
    QUALNAME = 'messages.getDialogs'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('exclude_pinned', 'exclude_pinned', 'flags.0?true'),
        ('folder_id', 'folder_id', 'flags.1?int'),
        ('offset_date', 'offset_date', 'int'),
        ('offset_id', 'offset_id', 'int'),
        ('offset_peer', 'offset_peer', 'InputPeer'),
        ('limit', 'limit', 'int'),
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'messages.Dialogs'

    def __init__(self, offset_date: int, offset_id: int, offset_peer: 'TLObject', limit: int, hash: int, exclude_pinned: bool = None, folder_id: int = None):
        self.exclude_pinned = exclude_pinned
        self.folder_id = folder_id
        self.offset_date = offset_date
        self.offset_id = offset_id
        self.offset_peer = offset_peer
        self.limit = limit
        self.hash = hash


@register
class GetHistoryRequest(TLRequest):
    """
    TL: messages.getHistory  (0x4423e6c5)
    Returns: messages.Messages

    peer: InputPeer
    offset_id: int
    offset_date: int
    add_offset: int
    limit: int
    max_id: int
    min_id: int
    hash: long
    """
    CONSTRUCTOR_ID = 0x4423e6c5
    QUALNAME = 'messages.getHistory'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('offset_id', 'offset_id', 'int'),
        ('offset_date', 'offset_date', 'int'),
        ('add_offset', 'add_offset', 'int'),
        ('limit', 'limit', 'int'),
        ('max_id', 'max_id', 'int'),
        ('min_id', 'min_id', 'int'),
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'messages.Messages'

    def __init__(self, peer: 'TLObject', offset_id: int, offset_date: int, add_offset: int, limit: int, max_id: int, min_id: int, hash: int):
        self.peer = peer
        self.offset_id = offset_id
        self.offset_date = offset_date
        self.add_offset = add_offset
        self.limit = limit
        self.max_id = max_id
        self.min_id = min_id
        self.hash = hash


@register
class SearchRequest(TLRequest):
    """
    TL: messages.search  (0xa0fda762)
    Returns: messages.Messages

    peer: InputPeer
    q: string
    from_id: flags.0?InputPeer
    top_msg_id: flags.1?int
    filter: MessagesFilter
    min_date: int
    max_date: int
    offset_id: int
    add_offset: int
    limit: int
    max_id: int
    min_id: int
    hash: long
    """
    CONSTRUCTOR_ID = 0xa0fda762
    QUALNAME = 'messages.search'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('peer', 'peer', 'InputPeer'),
        ('q', 'q', 'string'),
        ('from_id', 'from_id', 'flags.0?InputPeer'),
        ('top_msg_id', 'top_msg_id', 'flags.1?int'),
        ('filter', 'filter', 'MessagesFilter'),
        ('min_date', 'min_date', 'int'),
        ('max_date', 'max_date', 'int'),
        ('offset_id', 'offset_id', 'int'),
        ('add_offset', 'add_offset', 'int'),
        ('limit', 'limit', 'int'),
        ('max_id', 'max_id', 'int'),
        ('min_id', 'min_id', 'int'),
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'messages.Messages'

    def __init__(self, peer: 'TLObject', q: str, filter: 'TLObject', min_date: int, max_date: int, offset_id: int, add_offset: int, limit: int, max_id: int, min_id: int, hash: int, from_id: 'TLObject' = None, top_msg_id: int = None):
        self.peer = peer
        self.q = q
        self.from_id = from_id
        self.top_msg_id = top_msg_id
        self.filter = filter
        self.min_date = min_date
        self.max_date = max_date
        self.offset_id = offset_id
        self.add_offset = add_offset
        self.limit = limit
        self.max_id = max_id
        self.min_id = min_id
        self.hash = hash


@register
class ReadHistoryRequest(TLRequest):
    """
    TL: messages.readHistory  (0x0e306d3a)
    Returns: messages.AffectedMessages

    peer: InputPeer
    max_id: int
    """
    CONSTRUCTOR_ID = 0x0e306d3a
    QUALNAME = 'messages.readHistory'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('max_id', 'max_id', 'int'),
    )
    _RESULT = 'messages.AffectedMessages'

    def __init__(self, peer: 'TLObject', max_id: int):
        self.peer = peer
        self.max_id = max_id


@register
class DeleteHistoryRequest(TLRequest):
    """
    TL: messages.deleteHistory  (0x1c015b09)
    Returns: messages.AffectedHistory

    just_clear: flags.0?true
    revoke: flags.1?true
    peer: InputPeer
    max_id: int
    """
    CONSTRUCTOR_ID = 0x1c015b09
    QUALNAME = 'messages.deleteHistory'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('just_clear', 'just_clear', 'flags.0?true'),
        ('revoke', 'revoke', 'flags.1?true'),
        ('peer', 'peer', 'InputPeer'),
        ('max_id', 'max_id', 'int'),
    )
    _RESULT = 'messages.AffectedHistory'

    def __init__(self, peer: 'TLObject', max_id: int, just_clear: bool = None, revoke: bool = None):
        self.just_clear = just_clear
        self.revoke = revoke
        self.peer = peer
        self.max_id = max_id


@register
class DeleteMessagesRequest(TLRequest):
    """
    TL: messages.deleteMessages  (0xe58e95d2)
    Returns: messages.AffectedMessages

    revoke: flags.0?true
    id: Vector<int>
    """
    CONSTRUCTOR_ID = 0xe58e95d2
    QUALNAME = 'messages.deleteMessages'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('revoke', 'revoke', 'flags.0?true'),
        ('id', 'id', 'Vector<int>'),
    )
    _RESULT = 'messages.AffectedMessages'

    def __init__(self, id: list, revoke: bool = None):
        self.revoke = revoke
        self.id = id


@register
class ReceivedMessagesRequest(TLRequest):
    """
    TL: messages.receivedMessages  (0x05a954c0)
    Returns: Vector<ReceivedNotifyMessage>

    max_id: int
    """
    CONSTRUCTOR_ID = 0x05a954c0
    QUALNAME = 'messages.receivedMessages'
    _PARAMS = (
        ('max_id', 'max_id', 'int'),
    )
    _RESULT = 'Vector<ReceivedNotifyMessage>'

    def __init__(self, max_id: int):
        self.max_id = max_id


@register
class SetTypingRequest(TLRequest):
    """
    TL: messages.setTyping  (0x58943ee2)
    Returns: Bool

    peer: InputPeer
    top_msg_id: flags.0?int
    action: SendMessageAction
    """
    CONSTRUCTOR_ID = 0x58943ee2
    QUALNAME = 'messages.setTyping'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('peer', 'peer', 'InputPeer'),
        ('top_msg_id', 'top_msg_id', 'flags.0?int'),
        ('action', 'action', 'SendMessageAction'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject', action: 'TLObject', top_msg_id: int = None):
        self.peer = peer
        self.top_msg_id = top_msg_id
        self.action = action


@register
class SendMessageRequest(TLRequest):
    """
    TL: messages.sendMessage  (0x520c3870)
    Returns: Updates

    no_webpage: flags.1?true
    silent: flags.5?true
    background: flags.6?true
    clear_draft: flags.7?true
    peer: InputPeer
    reply_to_msg_id: flags.0?int
    message: string
    random_id: long
    reply_markup: flags.2?ReplyMarkup
    entities: flags.3?Vector<MessageEntity>
    schedule_date: flags.10?int
    noforwards: flags.14?true
    """
    CONSTRUCTOR_ID = 0x520c3870
    QUALNAME = 'messages.sendMessage'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('no_webpage', 'no_webpage', 'flags.1?true'),
        ('silent', 'silent', 'flags.5?true'),
        ('background', 'background', 'flags.6?true'),
        ('clear_draft', 'clear_draft', 'flags.7?true'),
        ('peer', 'peer', 'InputPeer'),
        ('reply_to_msg_id', 'reply_to_msg_id', 'flags.0?int'),
        ('message', 'message', 'string'),
        ('random_id', 'random_id', 'long'),
        ('reply_markup', 'reply_markup', 'flags.2?ReplyMarkup'),
        ('entities', 'entities', 'flags.3?Vector<MessageEntity>'),
        ('schedule_date', 'schedule_date', 'flags.10?int'),
        ('noforwards', 'noforwards', 'flags.14?true'),
    )
    _RESULT = 'Updates'

    def __init__(self, peer: 'TLObject', message: str, no_webpage: bool = None, silent: bool = None, background: bool = None, clear_draft: bool = None, reply_to_msg_id: int = None, random_id: int = None, reply_markup: 'TLObject' = None, entities: list = None, schedule_date: int = None, noforwards: bool = None):
        self.no_webpage = no_webpage
        self.silent = silent
        self.background = background
        self.clear_draft = clear_draft
        self.peer = peer
        self.reply_to_msg_id = reply_to_msg_id
        self.message = message
        self.random_id = random_id if random_id is not None else generate_random_long()
        self.reply_markup = reply_markup
        self.entities = entities
        self.schedule_date = schedule_date
        self.noforwards = noforwards


@register
class SendMediaRequest(TLRequest):
    """
    TL: messages.sendMedia  (0x3491eba9)
    Returns: Updates

    silent: flags.5?true
    background: flags.6?true
    clear_draft: flags.7?true
    peer: InputPeer
    reply_to_msg_id: flags.0?int
    media: InputMedia
    message: string
    random_id: long
    reply_markup: flags.2?ReplyMarkup
    entities: flags.3?Vector<MessageEntity>
    schedule_date: flags.10?int
    noforwards: flags.14?true
    """
    CONSTRUCTOR_ID = 0x3491eba9
    QUALNAME = 'messages.sendMedia'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('silent', 'silent', 'flags.5?true'),
        ('background', 'background', 'flags.6?true'),
        ('clear_draft', 'clear_draft', 'flags.7?true'),
        ('peer', 'peer', 'InputPeer'),
        ('reply_to_msg_id', 'reply_to_msg_id', 'flags.0?int'),
        ('media', 'media', 'InputMedia'),
        ('message', 'message', 'string'),
        ('random_id', 'random_id', 'long'),
        ('reply_markup', 'reply_markup', 'flags.2?ReplyMarkup'),
        ('entities', 'entities', 'flags.3?Vector<MessageEntity>'),
        ('schedule_date', 'schedule_date', 'flags.10?int'),
        ('noforwards', 'noforwards', 'flags.14?true'),
    )
    _RESULT = 'Updates'

    def __init__(self, peer: 'TLObject', media: 'TLObject', message: str, silent: bool = None, background: bool = None, clear_draft: bool = None, reply_to_msg_id: int = None, random_id: int = None, reply_markup: 'TLObject' = None, entities: list = None, schedule_date: int = None, noforwards: bool = None):
        self.silent = silent
        self.background = background
        self.clear_draft = clear_draft
        self.peer = peer
        self.reply_to_msg_id = reply_to_msg_id
        self.media = media
        self.message = message
        self.random_id = random_id if random_id is not None else generate_random_long()
        self.reply_markup = reply_markup
        self.entities = entities
        self.schedule_date = schedule_date
        self.noforwards = noforwards


@register
class ForwardMessagesRequest(TLRequest):
    """
    TL: messages.forwardMessages  (0xd9fee60e)
    Returns: Updates

    silent: flags.5?true
    background: flags.6?true
    with_my_score: flags.8?true
    drop_author: flags.11?true
    drop_media_captions: flags.12?true
    from_peer: InputPeer
    id: Vector<int>
    random_id: Vector<long>
    to_peer: InputPeer
    schedule_date: flags.10?int
    noforwards: flags.14?true
    """
    CONSTRUCTOR_ID = 0xd9fee60e
    QUALNAME = 'messages.forwardMessages'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('silent', 'silent', 'flags.5?true'),
        ('background', 'background', 'flags.6?true'),
        ('with_my_score', 'with_my_score', 'flags.8?true'),
        ('drop_author', 'drop_author', 'flags.11?true'),
        ('drop_media_captions', 'drop_media_captions', 'flags.12?true'),
        ('from_peer', 'from_peer', 'InputPeer'),
        ('id', 'id', 'Vector<int>'),
        ('random_id', 'random_id', 'Vector<long>'),
        ('to_peer', 'to_peer', 'InputPeer'),
        ('schedule_date', 'schedule_date', 'flags.10?int'),
        ('noforwards', 'noforwards', 'flags.14?true'),
    )
    _RESULT = 'Updates'

    def __init__(self, from_peer: 'TLObject', id: list, to_peer: 'TLObject', silent: bool = None, background: bool = None, with_my_score: bool = None, drop_author: bool = None, drop_media_captions: bool = None, random_id: list = None, schedule_date: int = None, noforwards: bool = None):
        self.silent = silent
        self.background = background
        self.with_my_score = with_my_score
        self.drop_author = drop_author
        self.drop_media_captions = drop_media_captions
        self.from_peer = from_peer
        self.id = id
        self.random_id = random_id
        self.to_peer = to_peer
        self.schedule_date = schedule_date
        self.noforwards = noforwards
        if self.random_id is None and isinstance(getattr(self, 'id', None), list):
            self.random_id = [generate_random_long() for _ in self.id]


@register
class ReportSpamRequest(TLRequest):
    """
    TL: messages.reportSpam  (0xcf1592db)
    Returns: Bool

    peer: InputPeer
    """
    CONSTRUCTOR_ID = 0xcf1592db
    QUALNAME = 'messages.reportSpam'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject'):
        self.peer = peer


@register
class GetPeerSettingsRequest(TLRequest):
    """
    TL: messages.getPeerSettings  (0x3672e09c)
    Returns: PeerSettings

    peer: InputPeer
    """
    CONSTRUCTOR_ID = 0x3672e09c
    QUALNAME = 'messages.getPeerSettings'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
    )
    _RESULT = 'PeerSettings'

    def __init__(self, peer: 'TLObject'):
        self.peer = peer


@register
class ReportRequest(TLRequest):
    """
    TL: messages.report  (0x8953ab4e)
    Returns: Bool

    peer: InputPeer
    id: Vector<int>
    reason: ReportReason
    message: string
    """
    CONSTRUCTOR_ID = 0x8953ab4e
    QUALNAME = 'messages.report'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('id', 'id', 'Vector<int>'),
        ('reason', 'reason', 'ReportReason'),
        ('message', 'message', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject', id: list, reason: 'TLObject', message: str):
        self.peer = peer
        self.id = id
        self.reason = reason
        self.message = message


@register
class GetChatsRequest(TLRequest):
    """
    TL: messages.getChats  (0x49e9528f)
    Returns: messages.Chats

    id: Vector<long>
    """
    CONSTRUCTOR_ID = 0x49e9528f
    QUALNAME = 'messages.getChats'
    _PARAMS = (
        ('id', 'id', 'Vector<long>'),
    )
    _RESULT = 'messages.Chats'

    def __init__(self, id: list):
        self.id = id


@register
class GetFullChatRequest(TLRequest):
    """
    TL: messages.getFullChat  (0xaeb00b34)
    Returns: messages.ChatFull

    chat_id: long
    """
    CONSTRUCTOR_ID = 0xaeb00b34
    QUALNAME = 'messages.getFullChat'
    _PARAMS = (
        ('chat_id', 'chat_id', 'long'),
    )
    _RESULT = 'messages.ChatFull'

    def __init__(self, chat_id: int):
        self.chat_id = chat_id


@register
class EditChatTitleRequest(TLRequest):
    """
    TL: messages.editChatTitle  (0x73783ffd)
    Returns: Updates

    chat_id: long
    title: string
    """
    CONSTRUCTOR_ID = 0x73783ffd
    QUALNAME = 'messages.editChatTitle'
    _PARAMS = (
        ('chat_id', 'chat_id', 'long'),
        ('title', 'title', 'string'),
    )
    _RESULT = 'Updates'

    def __init__(self, chat_id: int, title: str):
        self.chat_id = chat_id
        self.title = title


@register
class EditChatPhotoRequest(TLRequest):
    """
    TL: messages.editChatPhoto  (0x35ddd674)
    Returns: Updates

    chat_id: long
    photo: InputChatPhoto
    """
    CONSTRUCTOR_ID = 0x35ddd674
    QUALNAME = 'messages.editChatPhoto'
    _PARAMS = (
        ('chat_id', 'chat_id', 'long'),
        ('photo', 'photo', 'InputChatPhoto'),
    )
    _RESULT = 'Updates'

    def __init__(self, chat_id: int, photo: 'TLObject'):
        self.chat_id = chat_id
        self.photo = photo


@register
class AddChatUserRequest(TLRequest):
    """
    TL: messages.addChatUser  (0xf24753e3)
    Returns: Updates

    chat_id: long
    user_id: InputUser
    fwd_limit: int
    """
    CONSTRUCTOR_ID = 0xf24753e3
    QUALNAME = 'messages.addChatUser'
    _PARAMS = (
        ('chat_id', 'chat_id', 'long'),
        ('user_id', 'user_id', 'InputUser'),
        ('fwd_limit', 'fwd_limit', 'int'),
    )
    _RESULT = 'Updates'

    def __init__(self, chat_id: int, user_id: 'TLObject', fwd_limit: int):
        self.chat_id = chat_id
        self.user_id = user_id
        self.fwd_limit = fwd_limit


@register
class DeleteChatUserRequest(TLRequest):
    """
    TL: messages.deleteChatUser  (0xa2185cab)
    Returns: Updates

    revoke_history: flags.0?true
    chat_id: long
    user_id: InputUser
    """
    CONSTRUCTOR_ID = 0xa2185cab
    QUALNAME = 'messages.deleteChatUser'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('revoke_history', 'revoke_history', 'flags.0?true'),
        ('chat_id', 'chat_id', 'long'),
        ('user_id', 'user_id', 'InputUser'),
    )
    _RESULT = 'Updates'

    def __init__(self, chat_id: int, user_id: 'TLObject', revoke_history: bool = None):
        self.revoke_history = revoke_history
        self.chat_id = chat_id
        self.user_id = user_id


@register
class CreateChatRequest(TLRequest):
    """
    TL: messages.createChat  (0x09cb126e)
    Returns: Updates

    users: Vector<InputUser>
    title: string
    """
    CONSTRUCTOR_ID = 0x09cb126e
    QUALNAME = 'messages.createChat'
    _PARAMS = (
        ('users', 'users', 'Vector<InputUser>'),
        ('title', 'title', 'string'),
    )
    _RESULT = 'Updates'

    def __init__(self, users: list, title: str):
        self.users = users
        self.title = title


@register
class GetDhConfigRequest(TLRequest):
    """
    TL: messages.getDhConfig  (0x26cf8950)
    Returns: messages.DhConfig

    version: int
    random_length: int
    """
    CONSTRUCTOR_ID = 0x26cf8950
    QUALNAME = 'messages.getDhConfig'
    _PARAMS = (
        ('version', 'version', 'int'),
        ('random_length', 'random_length', 'int'),
    )
    _RESULT = 'messages.DhConfig'

    def __init__(self, version: int, random_length: int):
        self.version = version
        self.random_length = random_length


@register
class RequestEncryptionRequest(TLRequest):
    """
    TL: messages.requestEncryption  (0xf64daf43)
    Returns: EncryptedChat

    user_id: InputUser
    random_id: int
    g_a: bytes
    """
    CONSTRUCTOR_ID = 0xf64daf43
    QUALNAME = 'messages.requestEncryption'
    _PARAMS = (
        ('user_id', 'user_id', 'InputUser'),
        ('random_id', 'random_id', 'int'),
        ('g_a', 'g_a', 'bytes'),
    )
    _RESULT = 'EncryptedChat'

    def __init__(self, user_id: 'TLObject', g_a: bytes, random_id: int = None):
        self.user_id = user_id
        self.random_id = random_id
        self.g_a = g_a


@register
class AcceptEncryptionRequest(TLRequest):
    """
    TL: messages.acceptEncryption  (0x3dbc0415)
    Returns: EncryptedChat

    peer: InputEncryptedChat
    g_b: bytes
    key_fingerprint: long
    """
    CONSTRUCTOR_ID = 0x3dbc0415
    QUALNAME = 'messages.acceptEncryption'
    _PARAMS = (
        ('peer', 'peer', 'InputEncryptedChat'),
        ('g_b', 'g_b', 'bytes'),
        ('key_fingerprint', 'key_fingerprint', 'long'),
    )
    _RESULT = 'EncryptedChat'

    def __init__(self, peer: 'TLObject', g_b: bytes, key_fingerprint: int):
        self.peer = peer
        self.g_b = g_b
        self.key_fingerprint = key_fingerprint


@register
class DiscardEncryptionRequest(TLRequest):
    """
    TL: messages.discardEncryption  (0xf393aea0)
    Returns: Bool

    delete_history: flags.0?true
    chat_id: int
    """
    CONSTRUCTOR_ID = 0xf393aea0
    QUALNAME = 'messages.discardEncryption'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('delete_history', 'delete_history', 'flags.0?true'),
        ('chat_id', 'chat_id', 'int'),
    )
    _RESULT = 'Bool'

    def __init__(self, chat_id: int, delete_history: bool = None):
        self.delete_history = delete_history
        self.chat_id = chat_id


@register
class SetEncryptedTypingRequest(TLRequest):
    """
    TL: messages.setEncryptedTyping  (0x791451ed)
    Returns: Bool

    peer: InputEncryptedChat
    typing: Bool
    """
    CONSTRUCTOR_ID = 0x791451ed
    QUALNAME = 'messages.setEncryptedTyping'
    _PARAMS = (
        ('peer', 'peer', 'InputEncryptedChat'),
        ('typing', 'typing', 'Bool'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject', typing: bool):
        self.peer = peer
        self.typing = typing


@register
class ReadEncryptedHistoryRequest(TLRequest):
    """
    TL: messages.readEncryptedHistory  (0x7f4b690a)
    Returns: Bool

    peer: InputEncryptedChat
    max_date: int
    """
    CONSTRUCTOR_ID = 0x7f4b690a
    QUALNAME = 'messages.readEncryptedHistory'
    _PARAMS = (
        ('peer', 'peer', 'InputEncryptedChat'),
        ('max_date', 'max_date', 'int'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject', max_date: int):
        self.peer = peer
        self.max_date = max_date


@register
class SendEncryptedRequest(TLRequest):
    """
    TL: messages.sendEncrypted  (0x44fa7a15)
    Returns: messages.SentEncryptedMessage

    silent: flags.0?true
    peer: InputEncryptedChat
    random_id: long
    data: bytes
    """
    CONSTRUCTOR_ID = 0x44fa7a15
    QUALNAME = 'messages.sendEncrypted'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('silent', 'silent', 'flags.0?true'),
        ('peer', 'peer', 'InputEncryptedChat'),
        ('random_id', 'random_id', 'long'),
        ('data', 'data', 'bytes'),
    )
    _RESULT = 'messages.SentEncryptedMessage'

    def __init__(self, peer: 'TLObject', data: bytes, silent: bool = None, random_id: int = None):
        self.silent = silent
        self.peer = peer
        self.random_id = random_id if random_id is not None else generate_random_long()
        self.data = data


@register
class SendEncryptedFileRequest(TLRequest):
    """
    TL: messages.sendEncryptedFile  (0x5559481d)
    Returns: messages.SentEncryptedMessage

    silent: flags.0?true
    peer: InputEncryptedChat
    random_id: long
    data: bytes
    file: InputEncryptedFile
    """
    CONSTRUCTOR_ID = 0x5559481d
    QUALNAME = 'messages.sendEncryptedFile'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('silent', 'silent', 'flags.0?true'),
        ('peer', 'peer', 'InputEncryptedChat'),
        ('random_id', 'random_id', 'long'),
        ('data', 'data', 'bytes'),
        ('file', 'file', 'InputEncryptedFile'),
    )
    _RESULT = 'messages.SentEncryptedMessage'

    def __init__(self, peer: 'TLObject', data: bytes, file: 'TLObject', silent: bool = None, random_id: int = None):
        self.silent = silent
        self.peer = peer
        self.random_id = random_id if random_id is not None else generate_random_long()
        self.data = data
        self.file = file


@register
class SendEncryptedServiceRequest(TLRequest):
    """
    TL: messages.sendEncryptedService  (0x32d439a4)
    Returns: messages.SentEncryptedMessage

    peer: InputEncryptedChat
    random_id: long
    data: bytes
    """
    CONSTRUCTOR_ID = 0x32d439a4
    QUALNAME = 'messages.sendEncryptedService'
    _PARAMS = (
        ('peer', 'peer', 'InputEncryptedChat'),
        ('random_id', 'random_id', 'long'),
        ('data', 'data', 'bytes'),
    )
    _RESULT = 'messages.SentEncryptedMessage'

    def __init__(self, peer: 'TLObject', data: bytes, random_id: int = None):
        self.peer = peer
        self.random_id = random_id if random_id is not None else generate_random_long()
        self.data = data


@register
class ReceivedQueueRequest(TLRequest):
    """
    TL: messages.receivedQueue  (0x55a5bb66)
    Returns: Vector<long>

    max_qts: int
    """
    CONSTRUCTOR_ID = 0x55a5bb66
    QUALNAME = 'messages.receivedQueue'
    _PARAMS = (
        ('max_qts', 'max_qts', 'int'),
    )
    _RESULT = 'Vector<long>'

    def __init__(self, max_qts: int):
        self.max_qts = max_qts


@register
class ReportEncryptedSpamRequest(TLRequest):
    """
    TL: messages.reportEncryptedSpam  (0x4b0c8c0f)
    Returns: Bool

    peer: InputEncryptedChat
    """
    CONSTRUCTOR_ID = 0x4b0c8c0f
    QUALNAME = 'messages.reportEncryptedSpam'
    _PARAMS = (
        ('peer', 'peer', 'InputEncryptedChat'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject'):
        self.peer = peer


@register
class ReadMessageContentsRequest(TLRequest):
    """
    TL: messages.readMessageContents  (0x36a73f77)
    Returns: messages.AffectedMessages

    id: Vector<int>
    """
    CONSTRUCTOR_ID = 0x36a73f77
    QUALNAME = 'messages.readMessageContents'
    _PARAMS = (
        ('id', 'id', 'Vector<int>'),
    )
    _RESULT = 'messages.AffectedMessages'

    def __init__(self, id: list):
        self.id = id


@register
class GetStickersRequest(TLRequest):
    """
    TL: messages.getStickers  (0xd5a5d3a1)
    Returns: messages.Stickers

    emoticon: string
    hash: long
    """
    CONSTRUCTOR_ID = 0xd5a5d3a1
    QUALNAME = 'messages.getStickers'
    _PARAMS = (
        ('emoticon', 'emoticon', 'string'),
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'messages.Stickers'

    def __init__(self, emoticon: str, hash: int):
        self.emoticon = emoticon
        self.hash = hash


@register
class GetAllStickersRequest(TLRequest):
    """
    TL: messages.getAllStickers  (0xb8a0a1a8)
    Returns: messages.AllStickers

    hash: long
    """
    CONSTRUCTOR_ID = 0xb8a0a1a8
    QUALNAME = 'messages.getAllStickers'
    _PARAMS = (
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'messages.AllStickers'

    def __init__(self, hash: int):
        self.hash = hash


@register
class GetWebPagePreviewRequest(TLRequest):
    """
    TL: messages.getWebPagePreview  (0x8b68b0cc)
    Returns: MessageMedia

    message: string
    entities: flags.3?Vector<MessageEntity>
    """
    CONSTRUCTOR_ID = 0x8b68b0cc
    QUALNAME = 'messages.getWebPagePreview'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('message', 'message', 'string'),
        ('entities', 'entities', 'flags.3?Vector<MessageEntity>'),
    )
    _RESULT = 'MessageMedia'

    def __init__(self, message: str, entities: list = None):
        self.message = message
        self.entities = entities


@register
class ExportChatInviteRequest(TLRequest):
    """
    TL: messages.exportChatInvite  (0x14b9bcd7)
    Returns: ExportedChatInvite

    legacy_revoke_permanent: flags.2?true
    peer: InputPeer
    expire_date: flags.0?int
    usage_limit: flags.1?int
    """
    CONSTRUCTOR_ID = 0x14b9bcd7
    QUALNAME = 'messages.exportChatInvite'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('legacy_revoke_permanent', 'legacy_revoke_permanent', 'flags.2?true'),
        ('peer', 'peer', 'InputPeer'),
        ('expire_date', 'expire_date', 'flags.0?int'),
        ('usage_limit', 'usage_limit', 'flags.1?int'),
    )
    _RESULT = 'ExportedChatInvite'

    def __init__(self, peer: 'TLObject', legacy_revoke_permanent: bool = None, expire_date: int = None, usage_limit: int = None):
        self.legacy_revoke_permanent = legacy_revoke_permanent
        self.peer = peer
        self.expire_date = expire_date
        self.usage_limit = usage_limit


@register
class ExportChatInviteLayer84Request(TLRequest):
    """
    TL: messages.exportChatInviteLayer84  (0x7d885289)
    Returns: ExportedChatInvite

    chat_id: int
    """
    CONSTRUCTOR_ID = 0x7d885289
    QUALNAME = 'messages.exportChatInviteLayer84'
    _PARAMS = (
        ('chat_id', 'chat_id', 'int'),
    )
    _RESULT = 'ExportedChatInvite'

    def __init__(self, chat_id: int):
        self.chat_id = chat_id


@register
class CheckChatInviteRequest(TLRequest):
    """
    TL: messages.checkChatInvite  (0x3eadb1bb)
    Returns: ChatInvite

    hash: string
    """
    CONSTRUCTOR_ID = 0x3eadb1bb
    QUALNAME = 'messages.checkChatInvite'
    _PARAMS = (
        ('hash', 'hash', 'string'),
    )
    _RESULT = 'ChatInvite'

    def __init__(self, hash: str):
        self.hash = hash


@register
class ImportChatInviteRequest(TLRequest):
    """
    TL: messages.importChatInvite  (0x6c50051c)
    Returns: Updates

    hash: string
    """
    CONSTRUCTOR_ID = 0x6c50051c
    QUALNAME = 'messages.importChatInvite'
    _PARAMS = (
        ('hash', 'hash', 'string'),
    )
    _RESULT = 'Updates'

    def __init__(self, hash: str):
        self.hash = hash


@register
class GetStickerSetRequest(TLRequest):
    """
    TL: messages.getStickerSet  (0xc8a0ec74)
    Returns: messages.StickerSet

    stickerset: InputStickerSet
    hash: int
    """
    CONSTRUCTOR_ID = 0xc8a0ec74
    QUALNAME = 'messages.getStickerSet'
    _PARAMS = (
        ('stickerset', 'stickerset', 'InputStickerSet'),
        ('hash', 'hash', 'int'),
    )
    _RESULT = 'messages.StickerSet'

    def __init__(self, stickerset: 'TLObject', hash: int):
        self.stickerset = stickerset
        self.hash = hash


@register
class InstallStickerSetRequest(TLRequest):
    """
    TL: messages.installStickerSet  (0xc78fe460)
    Returns: messages.StickerSetInstallResult

    stickerset: InputStickerSet
    archived: Bool
    """
    CONSTRUCTOR_ID = 0xc78fe460
    QUALNAME = 'messages.installStickerSet'
    _PARAMS = (
        ('stickerset', 'stickerset', 'InputStickerSet'),
        ('archived', 'archived', 'Bool'),
    )
    _RESULT = 'messages.StickerSetInstallResult'

    def __init__(self, stickerset: 'TLObject', archived: bool):
        self.stickerset = stickerset
        self.archived = archived


@register
class UninstallStickerSetRequest(TLRequest):
    """
    TL: messages.uninstallStickerSet  (0xf96e55de)
    Returns: Bool

    stickerset: InputStickerSet
    """
    CONSTRUCTOR_ID = 0xf96e55de
    QUALNAME = 'messages.uninstallStickerSet'
    _PARAMS = (
        ('stickerset', 'stickerset', 'InputStickerSet'),
    )
    _RESULT = 'Bool'

    def __init__(self, stickerset: 'TLObject'):
        self.stickerset = stickerset


@register
class StartBotRequest(TLRequest):
    """
    TL: messages.startBot  (0xe6df7378)
    Returns: Updates

    bot: InputUser
    peer: InputPeer
    random_id: long
    start_param: string
    """
    CONSTRUCTOR_ID = 0xe6df7378
    QUALNAME = 'messages.startBot'
    _PARAMS = (
        ('bot', 'bot', 'InputUser'),
        ('peer', 'peer', 'InputPeer'),
        ('random_id', 'random_id', 'long'),
        ('start_param', 'start_param', 'string'),
    )
    _RESULT = 'Updates'

    def __init__(self, bot: 'TLObject', peer: 'TLObject', start_param: str, random_id: int = None):
        self.bot = bot
        self.peer = peer
        self.random_id = random_id if random_id is not None else generate_random_long()
        self.start_param = start_param


@register
class GetMessagesViewsRequest(TLRequest):
    """
    TL: messages.getMessagesViews  (0x5784d3e1)
    Returns: messages.MessageViews

    peer: InputPeer
    id: Vector<int>
    increment: Bool
    """
    CONSTRUCTOR_ID = 0x5784d3e1
    QUALNAME = 'messages.getMessagesViews'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('peer', 'peer', 'InputPeer'),
        ('id', 'id', 'Vector<int>'),
        ('increment', 'increment', 'Bool'),
    )
    _RESULT = 'messages.MessageViews'

    def __init__(self, peer: 'TLObject', id: list, increment: bool):
        self.peer = peer
        self.id = id
        self.increment = increment


@register
class EditChatAdminRequest(TLRequest):
    """
    TL: messages.editChatAdmin  (0xa85bd1c2)
    Returns: Bool

    chat_id: long
    user_id: InputUser
    is_admin: Bool
    """
    CONSTRUCTOR_ID = 0xa85bd1c2
    QUALNAME = 'messages.editChatAdmin'
    _PARAMS = (
        ('chat_id', 'chat_id', 'long'),
        ('user_id', 'user_id', 'InputUser'),
        ('is_admin', 'is_admin', 'Bool'),
    )
    _RESULT = 'Bool'

    def __init__(self, chat_id: int, user_id: 'TLObject', is_admin: bool):
        self.chat_id = chat_id
        self.user_id = user_id
        self.is_admin = is_admin


@register
class MigrateChatRequest(TLRequest):
    """
    TL: messages.migrateChat  (0xa2875319)
    Returns: Updates

    chat_id: long
    """
    CONSTRUCTOR_ID = 0xa2875319
    QUALNAME = 'messages.migrateChat'
    _PARAMS = (
        ('chat_id', 'chat_id', 'long'),
    )
    _RESULT = 'Updates'

    def __init__(self, chat_id: int):
        self.chat_id = chat_id


@register
class SearchGlobalRequest(TLRequest):
    """
    TL: messages.searchGlobal  (0x4bc6589a)
    Returns: messages.Messages

    folder_id: flags.0?int
    q: string
    filter: MessagesFilter
    min_date: int
    max_date: int
    offset_rate: int
    offset_peer: InputPeer
    offset_id: int
    limit: int
    """
    CONSTRUCTOR_ID = 0x4bc6589a
    QUALNAME = 'messages.searchGlobal'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('folder_id', 'folder_id', 'flags.0?int'),
        ('q', 'q', 'string'),
        ('filter', 'filter', 'MessagesFilter'),
        ('min_date', 'min_date', 'int'),
        ('max_date', 'max_date', 'int'),
        ('offset_rate', 'offset_rate', 'int'),
        ('offset_peer', 'offset_peer', 'InputPeer'),
        ('offset_id', 'offset_id', 'int'),
        ('limit', 'limit', 'int'),
    )
    _RESULT = 'messages.Messages'

    def __init__(self, q: str, filter: 'TLObject', min_date: int, max_date: int, offset_rate: int, offset_peer: 'TLObject', offset_id: int, limit: int, folder_id: int = None):
        self.folder_id = folder_id
        self.q = q
        self.filter = filter
        self.min_date = min_date
        self.max_date = max_date
        self.offset_rate = offset_rate
        self.offset_peer = offset_peer
        self.offset_id = offset_id
        self.limit = limit


@register
class SearchGlobalExtRequest(TLRequest):
    """
    TL: messages.searchGlobalExt  (0x2a6cac10)
    Returns: messages.Messages

    flags: int
    q: string
    offset_date: int
    offset_peer: InputPeer
    offset_id: int
    limit: int
    """
    CONSTRUCTOR_ID = 0x2a6cac10
    QUALNAME = 'messages.searchGlobalExt'
    _PARAMS = (
        ('flags', 'flags', 'int'),
        ('q', 'q', 'string'),
        ('offset_date', 'offset_date', 'int'),
        ('offset_peer', 'offset_peer', 'InputPeer'),
        ('offset_id', 'offset_id', 'int'),
        ('limit', 'limit', 'int'),
    )
    _RESULT = 'messages.Messages'

    def __init__(self, flags: int, q: str, offset_date: int, offset_peer: 'TLObject', offset_id: int, limit: int):
        self.flags = flags
        self.q = q
        self.offset_date = offset_date
        self.offset_peer = offset_peer
        self.offset_id = offset_id
        self.limit = limit


@register
class ReorderStickerSetsRequest(TLRequest):
    """
    TL: messages.reorderStickerSets  (0x78337739)
    Returns: Bool

    masks: flags.0?true
    order: Vector<long>
    """
    CONSTRUCTOR_ID = 0x78337739
    QUALNAME = 'messages.reorderStickerSets'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('masks', 'masks', 'flags.0?true'),
        ('order', 'order', 'Vector<long>'),
    )
    _RESULT = 'Bool'

    def __init__(self, order: list, masks: bool = None):
        self.masks = masks
        self.order = order


@register
class GetDocumentByHashRequest(TLRequest):
    """
    TL: messages.getDocumentByHash  (0x338e2464)
    Returns: Document

    sha256: bytes
    size: int
    mime_type: string
    """
    CONSTRUCTOR_ID = 0x338e2464
    QUALNAME = 'messages.getDocumentByHash'
    _PARAMS = (
        ('sha256', 'sha256', 'bytes'),
        ('size', 'size', 'int'),
        ('mime_type', 'mime_type', 'string'),
    )
    _RESULT = 'Document'

    def __init__(self, sha256: bytes, size: int, mime_type: str):
        self.sha256 = sha256
        self.size = size
        self.mime_type = mime_type


@register
class GetSavedGifsRequest(TLRequest):
    """
    TL: messages.getSavedGifs  (0x5cf09635)
    Returns: messages.SavedGifs

    hash: long
    """
    CONSTRUCTOR_ID = 0x5cf09635
    QUALNAME = 'messages.getSavedGifs'
    _PARAMS = (
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'messages.SavedGifs'

    def __init__(self, hash: int):
        self.hash = hash


@register
class SaveGifRequest(TLRequest):
    """
    TL: messages.saveGif  (0x327a30cb)
    Returns: Bool

    id: InputDocument
    unsave: Bool
    """
    CONSTRUCTOR_ID = 0x327a30cb
    QUALNAME = 'messages.saveGif'
    _PARAMS = (
        ('id', 'id', 'InputDocument'),
        ('unsave', 'unsave', 'Bool'),
    )
    _RESULT = 'Bool'

    def __init__(self, id: 'TLObject', unsave: bool):
        self.id = id
        self.unsave = unsave


@register
class GetInlineBotResultsRequest(TLRequest):
    """
    TL: messages.getInlineBotResults  (0x514e999d)
    Returns: messages.BotResults

    bot: InputUser
    peer: InputPeer
    geo_point: flags.0?InputGeoPoint
    query: string
    offset: string
    """
    CONSTRUCTOR_ID = 0x514e999d
    QUALNAME = 'messages.getInlineBotResults'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('bot', 'bot', 'InputUser'),
        ('peer', 'peer', 'InputPeer'),
        ('geo_point', 'geo_point', 'flags.0?InputGeoPoint'),
        ('query', 'query', 'string'),
        ('offset', 'offset', 'string'),
    )
    _RESULT = 'messages.BotResults'

    def __init__(self, bot: 'TLObject', peer: 'TLObject', query: str, offset: str, geo_point: 'TLObject' = None):
        self.bot = bot
        self.peer = peer
        self.geo_point = geo_point
        self.query = query
        self.offset = offset


@register
class SetInlineBotResultsRequest(TLRequest):
    """
    TL: messages.setInlineBotResults  (0xeb5ea206)
    Returns: Bool

    gallery: flags.0?true
    private: flags.1?true
    query_id: long
    results: Vector<InputBotInlineResult>
    cache_time: int
    next_offset: flags.2?string
    switch_pm: flags.3?InlineBotSwitchPM
    """
    CONSTRUCTOR_ID = 0xeb5ea206
    QUALNAME = 'messages.setInlineBotResults'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('gallery', 'gallery', 'flags.0?true'),
        ('private', 'private', 'flags.1?true'),
        ('query_id', 'query_id', 'long'),
        ('results', 'results', 'Vector<InputBotInlineResult>'),
        ('cache_time', 'cache_time', 'int'),
        ('next_offset', 'next_offset', 'flags.2?string'),
        ('switch_pm', 'switch_pm', 'flags.3?InlineBotSwitchPM'),
    )
    _RESULT = 'Bool'

    def __init__(self, query_id: int, results: list, cache_time: int, gallery: bool = None, private: bool = None, next_offset: str = None, switch_pm: 'TLObject' = None):
        self.gallery = gallery
        self.private = private
        self.query_id = query_id
        self.results = results
        self.cache_time = cache_time
        self.next_offset = next_offset
        self.switch_pm = switch_pm


@register
class SendInlineBotResultRequest(TLRequest):
    """
    TL: messages.sendInlineBotResult  (0x220815b0)
    Returns: Updates

    silent: flags.5?true
    background: flags.6?true
    clear_draft: flags.7?true
    hide_via: flags.11?true
    peer: InputPeer
    reply_to_msg_id: flags.0?int
    random_id: long
    query_id: long
    id: string
    schedule_date: flags.10?int
    """
    CONSTRUCTOR_ID = 0x220815b0
    QUALNAME = 'messages.sendInlineBotResult'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('silent', 'silent', 'flags.5?true'),
        ('background', 'background', 'flags.6?true'),
        ('clear_draft', 'clear_draft', 'flags.7?true'),
        ('hide_via', 'hide_via', 'flags.11?true'),
        ('peer', 'peer', 'InputPeer'),
        ('reply_to_msg_id', 'reply_to_msg_id', 'flags.0?int'),
        ('random_id', 'random_id', 'long'),
        ('query_id', 'query_id', 'long'),
        ('id', 'id', 'string'),
        ('schedule_date', 'schedule_date', 'flags.10?int'),
    )
    _RESULT = 'Updates'

    def __init__(self, peer: 'TLObject', query_id: int, id: str, silent: bool = None, background: bool = None, clear_draft: bool = None, hide_via: bool = None, reply_to_msg_id: int = None, random_id: int = None, schedule_date: int = None):
        self.silent = silent
        self.background = background
        self.clear_draft = clear_draft
        self.hide_via = hide_via
        self.peer = peer
        self.reply_to_msg_id = reply_to_msg_id
        self.random_id = random_id if random_id is not None else generate_random_long()
        self.query_id = query_id
        self.id = id
        self.schedule_date = schedule_date


@register
class GetMessageEditDataRequest(TLRequest):
    """
    TL: messages.getMessageEditData  (0xfda68d36)
    Returns: messages.MessageEditData

    peer: InputPeer
    id: int
    """
    CONSTRUCTOR_ID = 0xfda68d36
    QUALNAME = 'messages.getMessageEditData'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('id', 'id', 'int'),
    )
    _RESULT = 'messages.MessageEditData'

    def __init__(self, peer: 'TLObject', id: int):
        self.peer = peer
        self.id = id


@register
class EditMessageRequest(TLRequest):
    """
    TL: messages.editMessage  (0x48f71778)
    Returns: Updates

    no_webpage: flags.1?true
    peer: InputPeer
    id: int
    message: flags.11?string
    media: flags.14?InputMedia
    reply_markup: flags.2?ReplyMarkup
    entities: flags.3?Vector<MessageEntity>
    schedule_date: flags.15?int
    """
    CONSTRUCTOR_ID = 0x48f71778
    QUALNAME = 'messages.editMessage'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('no_webpage', 'no_webpage', 'flags.1?true'),
        ('peer', 'peer', 'InputPeer'),
        ('id', 'id', 'int'),
        ('message', 'message', 'flags.11?string'),
        ('media', 'media', 'flags.14?InputMedia'),
        ('reply_markup', 'reply_markup', 'flags.2?ReplyMarkup'),
        ('entities', 'entities', 'flags.3?Vector<MessageEntity>'),
        ('schedule_date', 'schedule_date', 'flags.15?int'),
    )
    _RESULT = 'Updates'

    def __init__(self, peer: 'TLObject', id: int, no_webpage: bool = None, message: str = None, media: 'TLObject' = None, reply_markup: 'TLObject' = None, entities: list = None, schedule_date: int = None):
        self.no_webpage = no_webpage
        self.peer = peer
        self.id = id
        self.message = message
        self.media = media
        self.reply_markup = reply_markup
        self.entities = entities
        self.schedule_date = schedule_date


@register
class EditInlineBotMessageRequest(TLRequest):
    """
    TL: messages.editInlineBotMessage  (0x83557dba)
    Returns: Bool

    no_webpage: flags.1?true
    id: InputBotInlineMessageID
    message: flags.11?string
    media: flags.14?InputMedia
    reply_markup: flags.2?ReplyMarkup
    entities: flags.3?Vector<MessageEntity>
    """
    CONSTRUCTOR_ID = 0x83557dba
    QUALNAME = 'messages.editInlineBotMessage'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('no_webpage', 'no_webpage', 'flags.1?true'),
        ('id', 'id', 'InputBotInlineMessageID'),
        ('message', 'message', 'flags.11?string'),
        ('media', 'media', 'flags.14?InputMedia'),
        ('reply_markup', 'reply_markup', 'flags.2?ReplyMarkup'),
        ('entities', 'entities', 'flags.3?Vector<MessageEntity>'),
    )
    _RESULT = 'Bool'

    def __init__(self, id: 'TLObject', no_webpage: bool = None, message: str = None, media: 'TLObject' = None, reply_markup: 'TLObject' = None, entities: list = None):
        self.no_webpage = no_webpage
        self.id = id
        self.message = message
        self.media = media
        self.reply_markup = reply_markup
        self.entities = entities


@register
class GetBotCallbackAnswerRequest(TLRequest):
    """
    TL: messages.getBotCallbackAnswer  (0x9342ca07)
    Returns: messages.BotCallbackAnswer

    game: flags.1?true
    peer: InputPeer
    msg_id: int
    data: flags.0?bytes
    password: flags.2?InputCheckPasswordSRP
    """
    CONSTRUCTOR_ID = 0x9342ca07
    QUALNAME = 'messages.getBotCallbackAnswer'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('game', 'game', 'flags.1?true'),
        ('peer', 'peer', 'InputPeer'),
        ('msg_id', 'msg_id', 'int'),
        ('data', 'data', 'flags.0?bytes'),
        ('password', 'password', 'flags.2?InputCheckPasswordSRP'),
    )
    _RESULT = 'messages.BotCallbackAnswer'

    def __init__(self, peer: 'TLObject', msg_id: int, game: bool = None, data: bytes = None, password: 'TLObject' = None):
        self.game = game
        self.peer = peer
        self.msg_id = msg_id
        self.data = data
        self.password = password


@register
class SetBotCallbackAnswerRequest(TLRequest):
    """
    TL: messages.setBotCallbackAnswer  (0xd58f130a)
    Returns: Bool

    alert: flags.1?true
    query_id: long
    message: flags.0?string
    url: flags.2?string
    cache_time: int
    """
    CONSTRUCTOR_ID = 0xd58f130a
    QUALNAME = 'messages.setBotCallbackAnswer'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('alert', 'alert', 'flags.1?true'),
        ('query_id', 'query_id', 'long'),
        ('message', 'message', 'flags.0?string'),
        ('url', 'url', 'flags.2?string'),
        ('cache_time', 'cache_time', 'int'),
    )
    _RESULT = 'Bool'

    def __init__(self, query_id: int, cache_time: int, alert: bool = None, message: str = None, url: str = None):
        self.alert = alert
        self.query_id = query_id
        self.message = message
        self.url = url
        self.cache_time = cache_time


@register
class GetPeerDialogsRequest(TLRequest):
    """
    TL: messages.getPeerDialogs  (0xe470bcfd)
    Returns: messages.PeerDialogs

    peers: Vector<InputPeer>
    """
    CONSTRUCTOR_ID = 0xe470bcfd
    QUALNAME = 'messages.getPeerDialogs'
    _PARAMS = (
        ('peers', 'peers', 'Vector<InputPeer>'),
    )
    _RESULT = 'messages.PeerDialogs'

    def __init__(self, peers: list):
        self.peers = peers


@register
class SaveDraftRequest(TLRequest):
    """
    TL: messages.saveDraft  (0xbc39e14b)
    Returns: Bool

    no_webpage: flags.1?true
    reply_to_msg_id: flags.0?int
    peer: InputPeer
    message: string
    entities: flags.3?Vector<MessageEntity>
    """
    CONSTRUCTOR_ID = 0xbc39e14b
    QUALNAME = 'messages.saveDraft'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('no_webpage', 'no_webpage', 'flags.1?true'),
        ('reply_to_msg_id', 'reply_to_msg_id', 'flags.0?int'),
        ('peer', 'peer', 'InputPeer'),
        ('message', 'message', 'string'),
        ('entities', 'entities', 'flags.3?Vector<MessageEntity>'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject', message: str, no_webpage: bool = None, reply_to_msg_id: int = None, entities: list = None):
        self.no_webpage = no_webpage
        self.reply_to_msg_id = reply_to_msg_id
        self.peer = peer
        self.message = message
        self.entities = entities


@register
class GetAllDraftsRequest(TLRequest):
    """
    TL: messages.getAllDrafts  (0x6a3f8d65)
    Returns: Updates
    """
    CONSTRUCTOR_ID = 0x6a3f8d65
    QUALNAME = 'messages.getAllDrafts'
    _PARAMS = (
    )
    _RESULT = 'Updates'

    def __init__(self):
        pass


@register
class GetFeaturedStickersRequest(TLRequest):
    """
    TL: messages.getFeaturedStickers  (0x64780b14)
    Returns: messages.FeaturedStickers

    hash: long
    """
    CONSTRUCTOR_ID = 0x64780b14
    QUALNAME = 'messages.getFeaturedStickers'
    _PARAMS = (
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'messages.FeaturedStickers'

    def __init__(self, hash: int):
        self.hash = hash


@register
class ReadFeaturedStickersRequest(TLRequest):
    """
    TL: messages.readFeaturedStickers  (0x5b118126)
    Returns: Bool

    id: Vector<long>
    """
    CONSTRUCTOR_ID = 0x5b118126
    QUALNAME = 'messages.readFeaturedStickers'
    _PARAMS = (
        ('id', 'id', 'Vector<long>'),
    )
    _RESULT = 'Bool'

    def __init__(self, id: list):
        self.id = id


@register
class GetRecentStickersRequest(TLRequest):
    """
    TL: messages.getRecentStickers  (0x9da9403b)
    Returns: messages.RecentStickers

    attached: flags.0?true
    hash: long
    """
    CONSTRUCTOR_ID = 0x9da9403b
    QUALNAME = 'messages.getRecentStickers'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('attached', 'attached', 'flags.0?true'),
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'messages.RecentStickers'

    def __init__(self, hash: int, attached: bool = None):
        self.attached = attached
        self.hash = hash


@register
class SaveRecentStickerRequest(TLRequest):
    """
    TL: messages.saveRecentSticker  (0x392718f8)
    Returns: Bool

    attached: flags.0?true
    id: InputDocument
    unsave: Bool
    """
    CONSTRUCTOR_ID = 0x392718f8
    QUALNAME = 'messages.saveRecentSticker'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('attached', 'attached', 'flags.0?true'),
        ('id', 'id', 'InputDocument'),
        ('unsave', 'unsave', 'Bool'),
    )
    _RESULT = 'Bool'

    def __init__(self, id: 'TLObject', unsave: bool, attached: bool = None):
        self.attached = attached
        self.id = id
        self.unsave = unsave


@register
class ClearRecentStickersRequest(TLRequest):
    """
    TL: messages.clearRecentStickers  (0x8999602d)
    Returns: Bool

    attached: flags.0?true
    """
    CONSTRUCTOR_ID = 0x8999602d
    QUALNAME = 'messages.clearRecentStickers'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('attached', 'attached', 'flags.0?true'),
    )
    _RESULT = 'Bool'

    def __init__(self, attached: bool = None):
        self.attached = attached


@register
class GetArchivedStickersRequest(TLRequest):
    """
    TL: messages.getArchivedStickers  (0x57f17692)
    Returns: messages.ArchivedStickers

    masks: flags.0?true
    offset_id: long
    limit: int
    """
    CONSTRUCTOR_ID = 0x57f17692
    QUALNAME = 'messages.getArchivedStickers'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('masks', 'masks', 'flags.0?true'),
        ('offset_id', 'offset_id', 'long'),
        ('limit', 'limit', 'int'),
    )
    _RESULT = 'messages.ArchivedStickers'

    def __init__(self, offset_id: int, limit: int, masks: bool = None):
        self.masks = masks
        self.offset_id = offset_id
        self.limit = limit


@register
class GetMaskStickersRequest(TLRequest):
    """
    TL: messages.getMaskStickers  (0x640f82b8)
    Returns: messages.AllStickers

    hash: long
    """
    CONSTRUCTOR_ID = 0x640f82b8
    QUALNAME = 'messages.getMaskStickers'
    _PARAMS = (
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'messages.AllStickers'

    def __init__(self, hash: int):
        self.hash = hash


@register
class GetAttachedStickersRequest(TLRequest):
    """
    TL: messages.getAttachedStickers  (0xcc5b67cc)
    Returns: Vector<StickerSetCovered>

    media: InputStickeredMedia
    """
    CONSTRUCTOR_ID = 0xcc5b67cc
    QUALNAME = 'messages.getAttachedStickers'
    _PARAMS = (
        ('media', 'media', 'InputStickeredMedia'),
    )
    _RESULT = 'Vector<StickerSetCovered>'

    def __init__(self, media: 'TLObject'):
        self.media = media


@register
class SetGameScoreRequest(TLRequest):
    """
    TL: messages.setGameScore  (0x8ef8ecc0)
    Returns: Updates

    edit_message: flags.0?true
    force: flags.1?true
    peer: InputPeer
    id: int
    user_id: InputUser
    score: int
    """
    CONSTRUCTOR_ID = 0x8ef8ecc0
    QUALNAME = 'messages.setGameScore'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('edit_message', 'edit_message', 'flags.0?true'),
        ('force', 'force', 'flags.1?true'),
        ('peer', 'peer', 'InputPeer'),
        ('id', 'id', 'int'),
        ('user_id', 'user_id', 'InputUser'),
        ('score', 'score', 'int'),
    )
    _RESULT = 'Updates'

    def __init__(self, peer: 'TLObject', id: int, user_id: 'TLObject', score: int, edit_message: bool = None, force: bool = None):
        self.edit_message = edit_message
        self.force = force
        self.peer = peer
        self.id = id
        self.user_id = user_id
        self.score = score


@register
class SetInlineGameScoreRequest(TLRequest):
    """
    TL: messages.setInlineGameScore  (0x15ad9f64)
    Returns: Bool

    edit_message: flags.0?true
    force: flags.1?true
    id: InputBotInlineMessageID
    user_id: InputUser
    score: int
    """
    CONSTRUCTOR_ID = 0x15ad9f64
    QUALNAME = 'messages.setInlineGameScore'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('edit_message', 'edit_message', 'flags.0?true'),
        ('force', 'force', 'flags.1?true'),
        ('id', 'id', 'InputBotInlineMessageID'),
        ('user_id', 'user_id', 'InputUser'),
        ('score', 'score', 'int'),
    )
    _RESULT = 'Bool'

    def __init__(self, id: 'TLObject', user_id: 'TLObject', score: int, edit_message: bool = None, force: bool = None):
        self.edit_message = edit_message
        self.force = force
        self.id = id
        self.user_id = user_id
        self.score = score


@register
class GetGameHighScoresRequest(TLRequest):
    """
    TL: messages.getGameHighScores  (0xe822649d)
    Returns: messages.HighScores

    peer: InputPeer
    id: int
    user_id: InputUser
    """
    CONSTRUCTOR_ID = 0xe822649d
    QUALNAME = 'messages.getGameHighScores'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('id', 'id', 'int'),
        ('user_id', 'user_id', 'InputUser'),
    )
    _RESULT = 'messages.HighScores'

    def __init__(self, peer: 'TLObject', id: int, user_id: 'TLObject'):
        self.peer = peer
        self.id = id
        self.user_id = user_id


@register
class GetInlineGameHighScoresRequest(TLRequest):
    """
    TL: messages.getInlineGameHighScores  (0x0f635e1b)
    Returns: messages.HighScores

    id: InputBotInlineMessageID
    user_id: InputUser
    """
    CONSTRUCTOR_ID = 0x0f635e1b
    QUALNAME = 'messages.getInlineGameHighScores'
    _PARAMS = (
        ('id', 'id', 'InputBotInlineMessageID'),
        ('user_id', 'user_id', 'InputUser'),
    )
    _RESULT = 'messages.HighScores'

    def __init__(self, id: 'TLObject', user_id: 'TLObject'):
        self.id = id
        self.user_id = user_id


@register
class GetCommonChatsRequest(TLRequest):
    """
    TL: messages.getCommonChats  (0xe40ca104)
    Returns: messages.Chats

    user_id: InputUser
    max_id: long
    limit: int
    """
    CONSTRUCTOR_ID = 0xe40ca104
    QUALNAME = 'messages.getCommonChats'
    _PARAMS = (
        ('user_id', 'user_id', 'InputUser'),
        ('max_id', 'max_id', 'long'),
        ('limit', 'limit', 'int'),
    )
    _RESULT = 'messages.Chats'

    def __init__(self, user_id: 'TLObject', max_id: int, limit: int):
        self.user_id = user_id
        self.max_id = max_id
        self.limit = limit


@register
class GetAllChatsRequest(TLRequest):
    """
    TL: messages.getAllChats  (0x875f74be)
    Returns: messages.Chats

    except_ids: Vector<long>
    """
    CONSTRUCTOR_ID = 0x875f74be
    QUALNAME = 'messages.getAllChats'
    _PARAMS = (
        ('except_ids', 'except_ids', 'Vector<long>'),
    )
    _RESULT = 'messages.Chats'

    def __init__(self, except_ids: list):
        self.except_ids = except_ids


@register
class GetWebPageRequest(TLRequest):
    """
    TL: messages.getWebPage  (0x32ca8f91)
    Returns: WebPage

    url: string
    hash: int
    """
    CONSTRUCTOR_ID = 0x32ca8f91
    QUALNAME = 'messages.getWebPage'
    _PARAMS = (
        ('url', 'url', 'string'),
        ('hash', 'hash', 'int'),
    )
    _RESULT = 'WebPage'

    def __init__(self, url: str, hash: int):
        self.url = url
        self.hash = hash


@register
class ToggleDialogPinRequest(TLRequest):
    """
    TL: messages.toggleDialogPin  (0xa731e257)
    Returns: Bool

    pinned: flags.0?true
    peer: InputDialogPeer
    """
    CONSTRUCTOR_ID = 0xa731e257
    QUALNAME = 'messages.toggleDialogPin'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('pinned', 'pinned', 'flags.0?true'),
        ('peer', 'peer', 'InputDialogPeer'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject', pinned: bool = None):
        self.pinned = pinned
        self.peer = peer


@register
class ReorderPinnedDialogsRequest(TLRequest):
    """
    TL: messages.reorderPinnedDialogs  (0x3b1adf37)
    Returns: Bool

    force: flags.0?true
    folder_id: int
    order: Vector<InputDialogPeer>
    """
    CONSTRUCTOR_ID = 0x3b1adf37
    QUALNAME = 'messages.reorderPinnedDialogs'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('force', 'force', 'flags.0?true'),
        ('folder_id', 'folder_id', 'int'),
        ('order', 'order', 'Vector<InputDialogPeer>'),
    )
    _RESULT = 'Bool'

    def __init__(self, folder_id: int, order: list, force: bool = None):
        self.force = force
        self.folder_id = folder_id
        self.order = order


@register
class GetPinnedDialogsRequest(TLRequest):
    """
    TL: messages.getPinnedDialogs  (0xd6b94df2)
    Returns: messages.PeerDialogs

    folder_id: int
    """
    CONSTRUCTOR_ID = 0xd6b94df2
    QUALNAME = 'messages.getPinnedDialogs'
    _PARAMS = (
        ('folder_id', 'folder_id', 'int'),
    )
    _RESULT = 'messages.PeerDialogs'

    def __init__(self, folder_id: int):
        self.folder_id = folder_id


@register
class SetBotShippingResultsRequest(TLRequest):
    """
    TL: messages.setBotShippingResults  (0xe5f672fa)
    Returns: Bool

    query_id: long
    error: flags.0?string
    shipping_options: flags.1?Vector<ShippingOption>
    """
    CONSTRUCTOR_ID = 0xe5f672fa
    QUALNAME = 'messages.setBotShippingResults'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('query_id', 'query_id', 'long'),
        ('error', 'error', 'flags.0?string'),
        ('shipping_options', 'shipping_options', 'flags.1?Vector<ShippingOption>'),
    )
    _RESULT = 'Bool'

    def __init__(self, query_id: int, error: str = None, shipping_options: list = None):
        self.query_id = query_id
        self.error = error
        self.shipping_options = shipping_options


@register
class SetBotPrecheckoutResultsRequest(TLRequest):
    """
    TL: messages.setBotPrecheckoutResults  (0x09c2dd95)
    Returns: Bool

    success: flags.1?true
    query_id: long
    error: flags.0?string
    """
    CONSTRUCTOR_ID = 0x09c2dd95
    QUALNAME = 'messages.setBotPrecheckoutResults'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('success', 'success', 'flags.1?true'),
        ('query_id', 'query_id', 'long'),
        ('error', 'error', 'flags.0?string'),
    )
    _RESULT = 'Bool'

    def __init__(self, query_id: int, success: bool = None, error: str = None):
        self.success = success
        self.query_id = query_id
        self.error = error


@register
class UploadMediaRequest(TLRequest):
    """
    TL: messages.uploadMedia  (0x519bc2b1)
    Returns: MessageMedia

    peer: InputPeer
    media: InputMedia
    """
    CONSTRUCTOR_ID = 0x519bc2b1
    QUALNAME = 'messages.uploadMedia'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('media', 'media', 'InputMedia'),
    )
    _RESULT = 'MessageMedia'

    def __init__(self, peer: 'TLObject', media: 'TLObject'):
        self.peer = peer
        self.media = media


@register
class SendScreenshotNotificationRequest(TLRequest):
    """
    TL: messages.sendScreenshotNotification  (0xc97df020)
    Returns: Updates

    peer: InputPeer
    reply_to_msg_id: int
    random_id: long
    """
    CONSTRUCTOR_ID = 0xc97df020
    QUALNAME = 'messages.sendScreenshotNotification'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('reply_to_msg_id', 'reply_to_msg_id', 'int'),
        ('random_id', 'random_id', 'long'),
    )
    _RESULT = 'Updates'

    def __init__(self, peer: 'TLObject', reply_to_msg_id: int, random_id: int = None):
        self.peer = peer
        self.reply_to_msg_id = reply_to_msg_id
        self.random_id = random_id if random_id is not None else generate_random_long()


@register
class GetFavedStickersRequest(TLRequest):
    """
    TL: messages.getFavedStickers  (0x04f1aaa9)
    Returns: messages.FavedStickers

    hash: long
    """
    CONSTRUCTOR_ID = 0x04f1aaa9
    QUALNAME = 'messages.getFavedStickers'
    _PARAMS = (
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'messages.FavedStickers'

    def __init__(self, hash: int):
        self.hash = hash


@register
class FaveStickerRequest(TLRequest):
    """
    TL: messages.faveSticker  (0xb9ffc55b)
    Returns: Bool

    id: InputDocument
    unfave: Bool
    """
    CONSTRUCTOR_ID = 0xb9ffc55b
    QUALNAME = 'messages.faveSticker'
    _PARAMS = (
        ('id', 'id', 'InputDocument'),
        ('unfave', 'unfave', 'Bool'),
    )
    _RESULT = 'Bool'

    def __init__(self, id: 'TLObject', unfave: bool):
        self.id = id
        self.unfave = unfave


@register
class GetUnreadMentionsRequest(TLRequest):
    """
    TL: messages.getUnreadMentions  (0x46578472)
    Returns: messages.Messages

    peer: InputPeer
    offset_id: int
    add_offset: int
    limit: int
    max_id: int
    min_id: int
    """
    CONSTRUCTOR_ID = 0x46578472
    QUALNAME = 'messages.getUnreadMentions'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('offset_id', 'offset_id', 'int'),
        ('add_offset', 'add_offset', 'int'),
        ('limit', 'limit', 'int'),
        ('max_id', 'max_id', 'int'),
        ('min_id', 'min_id', 'int'),
    )
    _RESULT = 'messages.Messages'

    def __init__(self, peer: 'TLObject', offset_id: int, add_offset: int, limit: int, max_id: int, min_id: int):
        self.peer = peer
        self.offset_id = offset_id
        self.add_offset = add_offset
        self.limit = limit
        self.max_id = max_id
        self.min_id = min_id


@register
class ReadMentionsRequest(TLRequest):
    """
    TL: messages.readMentions  (0x0f0189d3)
    Returns: messages.AffectedHistory

    peer: InputPeer
    """
    CONSTRUCTOR_ID = 0x0f0189d3
    QUALNAME = 'messages.readMentions'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
    )
    _RESULT = 'messages.AffectedHistory'

    def __init__(self, peer: 'TLObject'):
        self.peer = peer


@register
class GetRecentLocationsRequest(TLRequest):
    """
    TL: messages.getRecentLocations  (0x702a40e0)
    Returns: messages.Messages

    peer: InputPeer
    limit: int
    hash: long
    """
    CONSTRUCTOR_ID = 0x702a40e0
    QUALNAME = 'messages.getRecentLocations'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('limit', 'limit', 'int'),
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'messages.Messages'

    def __init__(self, peer: 'TLObject', limit: int, hash: int):
        self.peer = peer
        self.limit = limit
        self.hash = hash


@register
class SendMultiMediaRequest(TLRequest):
    """
    TL: messages.sendMultiMedia  (0xcc0110cb)
    Returns: Updates

    silent: flags.5?true
    background: flags.6?true
    clear_draft: flags.7?true
    peer: InputPeer
    reply_to_msg_id: flags.0?int
    multi_media: Vector<InputSingleMedia>
    schedule_date: flags.10?int
    noforwards: flags.14?true
    """
    CONSTRUCTOR_ID = 0xcc0110cb
    QUALNAME = 'messages.sendMultiMedia'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('silent', 'silent', 'flags.5?true'),
        ('background', 'background', 'flags.6?true'),
        ('clear_draft', 'clear_draft', 'flags.7?true'),
        ('peer', 'peer', 'InputPeer'),
        ('reply_to_msg_id', 'reply_to_msg_id', 'flags.0?int'),
        ('multi_media', 'multi_media', 'Vector<InputSingleMedia>'),
        ('schedule_date', 'schedule_date', 'flags.10?int'),
        ('noforwards', 'noforwards', 'flags.14?true'),
    )
    _RESULT = 'Updates'

    def __init__(self, peer: 'TLObject', multi_media: list, silent: bool = None, background: bool = None, clear_draft: bool = None, reply_to_msg_id: int = None, schedule_date: int = None, noforwards: bool = None):
        self.silent = silent
        self.background = background
        self.clear_draft = clear_draft
        self.peer = peer
        self.reply_to_msg_id = reply_to_msg_id
        self.multi_media = multi_media
        self.schedule_date = schedule_date
        self.noforwards = noforwards


@register
class UploadEncryptedFileRequest(TLRequest):
    """
    TL: messages.uploadEncryptedFile  (0x5057c497)
    Returns: EncryptedFile

    peer: InputEncryptedChat
    file: InputEncryptedFile
    """
    CONSTRUCTOR_ID = 0x5057c497
    QUALNAME = 'messages.uploadEncryptedFile'
    _PARAMS = (
        ('peer', 'peer', 'InputEncryptedChat'),
        ('file', 'file', 'InputEncryptedFile'),
    )
    _RESULT = 'EncryptedFile'

    def __init__(self, peer: 'TLObject', file: 'TLObject'):
        self.peer = peer
        self.file = file


@register
class SearchStickerSetsRequest(TLRequest):
    """
    TL: messages.searchStickerSets  (0x35705b8a)
    Returns: messages.FoundStickerSets

    exclude_featured: flags.0?true
    q: string
    hash: long
    """
    CONSTRUCTOR_ID = 0x35705b8a
    QUALNAME = 'messages.searchStickerSets'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('exclude_featured', 'exclude_featured', 'flags.0?true'),
        ('q', 'q', 'string'),
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'messages.FoundStickerSets'

    def __init__(self, q: str, hash: int, exclude_featured: bool = None):
        self.exclude_featured = exclude_featured
        self.q = q
        self.hash = hash


@register
class GetSplitRangesRequest(TLRequest):
    """
    TL: messages.getSplitRanges  (0x1cff7e08)
    Returns: Vector<MessageRange>
    """
    CONSTRUCTOR_ID = 0x1cff7e08
    QUALNAME = 'messages.getSplitRanges'
    _PARAMS = (
    )
    _RESULT = 'Vector<MessageRange>'

    def __init__(self):
        pass


@register
class MarkDialogUnreadRequest(TLRequest):
    """
    TL: messages.markDialogUnread  (0xc286d98f)
    Returns: Bool

    unread: flags.0?true
    peer: InputDialogPeer
    """
    CONSTRUCTOR_ID = 0xc286d98f
    QUALNAME = 'messages.markDialogUnread'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('unread', 'unread', 'flags.0?true'),
        ('peer', 'peer', 'InputDialogPeer'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject', unread: bool = None):
        self.unread = unread
        self.peer = peer


@register
class GetDialogUnreadMarksRequest(TLRequest):
    """
    TL: messages.getDialogUnreadMarks  (0x22e24e22)
    Returns: Vector<DialogPeer>
    """
    CONSTRUCTOR_ID = 0x22e24e22
    QUALNAME = 'messages.getDialogUnreadMarks'
    _PARAMS = (
    )
    _RESULT = 'Vector<DialogPeer>'

    def __init__(self):
        pass


@register
class ClearAllDraftsRequest(TLRequest):
    """
    TL: messages.clearAllDrafts  (0x7e58ee9c)
    Returns: Bool
    """
    CONSTRUCTOR_ID = 0x7e58ee9c
    QUALNAME = 'messages.clearAllDrafts'
    _PARAMS = (
    )
    _RESULT = 'Bool'

    def __init__(self):
        pass


@register
class UpdatePinnedMessageRequest(TLRequest):
    """
    TL: messages.updatePinnedMessage  (0xd2aaf7ec)
    Returns: Updates

    silent: flags.0?true
    unpin: flags.1?true
    pm_oneside: flags.2?true
    peer: InputPeer
    id: int
    """
    CONSTRUCTOR_ID = 0xd2aaf7ec
    QUALNAME = 'messages.updatePinnedMessage'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('silent', 'silent', 'flags.0?true'),
        ('unpin', 'unpin', 'flags.1?true'),
        ('pm_oneside', 'pm_oneside', 'flags.2?true'),
        ('peer', 'peer', 'InputPeer'),
        ('id', 'id', 'int'),
    )
    _RESULT = 'Updates'

    def __init__(self, peer: 'TLObject', id: int, silent: bool = None, unpin: bool = None, pm_oneside: bool = None):
        self.silent = silent
        self.unpin = unpin
        self.pm_oneside = pm_oneside
        self.peer = peer
        self.id = id


@register
class SendVoteRequest(TLRequest):
    """
    TL: messages.sendVote  (0x10ea6184)
    Returns: Updates

    peer: InputPeer
    msg_id: int
    options: Vector<bytes>
    """
    CONSTRUCTOR_ID = 0x10ea6184
    QUALNAME = 'messages.sendVote'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('msg_id', 'msg_id', 'int'),
        ('options', 'options', 'Vector<bytes>'),
    )
    _RESULT = 'Updates'

    def __init__(self, peer: 'TLObject', msg_id: int, options: list):
        self.peer = peer
        self.msg_id = msg_id
        self.options = options


@register
class GetPollResultsRequest(TLRequest):
    """
    TL: messages.getPollResults  (0x73bb643b)
    Returns: Updates

    peer: InputPeer
    msg_id: int
    """
    CONSTRUCTOR_ID = 0x73bb643b
    QUALNAME = 'messages.getPollResults'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('msg_id', 'msg_id', 'int'),
    )
    _RESULT = 'Updates'

    def __init__(self, peer: 'TLObject', msg_id: int):
        self.peer = peer
        self.msg_id = msg_id


@register
class GetOnlinesRequest(TLRequest):
    """
    TL: messages.getOnlines  (0x6e2be050)
    Returns: ChatOnlines

    peer: InputPeer
    """
    CONSTRUCTOR_ID = 0x6e2be050
    QUALNAME = 'messages.getOnlines'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
    )
    _RESULT = 'ChatOnlines'

    def __init__(self, peer: 'TLObject'):
        self.peer = peer


@register
class GetStatsURLRequest(TLRequest):
    """
    TL: messages.getStatsURL  (0x812c2ae6)
    Returns: StatsURL

    dark: flags.0?true
    peer: InputPeer
    params: string
    """
    CONSTRUCTOR_ID = 0x812c2ae6
    QUALNAME = 'messages.getStatsURL'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('dark', 'dark', 'flags.0?true'),
        ('peer', 'peer', 'InputPeer'),
        ('params', 'params', 'string'),
    )
    _RESULT = 'StatsURL'

    def __init__(self, peer: 'TLObject', params: str, dark: bool = None):
        self.dark = dark
        self.peer = peer
        self.params = params


@register
class EditChatAboutRequest(TLRequest):
    """
    TL: messages.editChatAbout  (0xdef60797)
    Returns: Bool

    peer: InputPeer
    about: string
    """
    CONSTRUCTOR_ID = 0xdef60797
    QUALNAME = 'messages.editChatAbout'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('about', 'about', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject', about: str):
        self.peer = peer
        self.about = about


@register
class EditChatDefaultBannedRightsRequest(TLRequest):
    """
    TL: messages.editChatDefaultBannedRights  (0xa5866b41)
    Returns: Updates

    peer: InputPeer
    banned_rights: ChatBannedRights
    """
    CONSTRUCTOR_ID = 0xa5866b41
    QUALNAME = 'messages.editChatDefaultBannedRights'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('banned_rights', 'banned_rights', 'ChatBannedRights'),
    )
    _RESULT = 'Updates'

    def __init__(self, peer: 'TLObject', banned_rights: 'TLObject'):
        self.peer = peer
        self.banned_rights = banned_rights


@register
class GetEmojiKeywordsRequest(TLRequest):
    """
    TL: messages.getEmojiKeywords  (0x35a0e062)
    Returns: EmojiKeywordsDifference

    lang_code: string
    """
    CONSTRUCTOR_ID = 0x35a0e062
    QUALNAME = 'messages.getEmojiKeywords'
    _PARAMS = (
        ('lang_code', 'lang_code', 'string'),
    )
    _RESULT = 'EmojiKeywordsDifference'

    def __init__(self, lang_code: str):
        self.lang_code = lang_code


@register
class GetEmojiKeywordsDifferenceRequest(TLRequest):
    """
    TL: messages.getEmojiKeywordsDifference  (0x1508b6af)
    Returns: EmojiKeywordsDifference

    lang_code: string
    from_version: int
    """
    CONSTRUCTOR_ID = 0x1508b6af
    QUALNAME = 'messages.getEmojiKeywordsDifference'
    _PARAMS = (
        ('lang_code', 'lang_code', 'string'),
        ('from_version', 'from_version', 'int'),
    )
    _RESULT = 'EmojiKeywordsDifference'

    def __init__(self, lang_code: str, from_version: int):
        self.lang_code = lang_code
        self.from_version = from_version


@register
class GetEmojiKeywordsLanguagesRequest(TLRequest):
    """
    TL: messages.getEmojiKeywordsLanguages  (0x4e9963b2)
    Returns: Vector<EmojiLanguage>

    lang_codes: Vector<string>
    """
    CONSTRUCTOR_ID = 0x4e9963b2
    QUALNAME = 'messages.getEmojiKeywordsLanguages'
    _PARAMS = (
        ('lang_codes', 'lang_codes', 'Vector<string>'),
    )
    _RESULT = 'Vector<EmojiLanguage>'

    def __init__(self, lang_codes: list):
        self.lang_codes = lang_codes


@register
class GetEmojiURLRequest(TLRequest):
    """
    TL: messages.getEmojiURL  (0xd5b10c26)
    Returns: EmojiURL

    lang_code: string
    """
    CONSTRUCTOR_ID = 0xd5b10c26
    QUALNAME = 'messages.getEmojiURL'
    _PARAMS = (
        ('lang_code', 'lang_code', 'string'),
    )
    _RESULT = 'EmojiURL'

    def __init__(self, lang_code: str):
        self.lang_code = lang_code


@register
class GetSearchCountersRequest(TLRequest):
    """
    TL: messages.getSearchCounters  (0x732eef00)
    Returns: Vector<messages.SearchCounter>

    peer: InputPeer
    filters: Vector<MessagesFilter>
    """
    CONSTRUCTOR_ID = 0x732eef00
    QUALNAME = 'messages.getSearchCounters'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('filters', 'filters', 'Vector<MessagesFilter>'),
    )
    _RESULT = 'Vector<messages.SearchCounter>'

    def __init__(self, peer: 'TLObject', filters: list):
        self.peer = peer
        self.filters = filters


@register
class RequestUrlAuthRequest(TLRequest):
    """
    TL: messages.requestUrlAuth  (0x198fb446)
    Returns: UrlAuthResult

    peer: flags.1?InputPeer
    msg_id: flags.1?int
    button_id: flags.1?int
    url: flags.2?string
    """
    CONSTRUCTOR_ID = 0x198fb446
    QUALNAME = 'messages.requestUrlAuth'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('peer', 'peer', 'flags.1?InputPeer'),
        ('msg_id', 'msg_id', 'flags.1?int'),
        ('button_id', 'button_id', 'flags.1?int'),
        ('url', 'url', 'flags.2?string'),
    )
    _RESULT = 'UrlAuthResult'

    def __init__(self, peer: 'TLObject' = None, msg_id: int = None, button_id: int = None, url: str = None):
        self.peer = peer
        self.msg_id = msg_id
        self.button_id = button_id
        self.url = url


@register
class AcceptUrlAuthRequest(TLRequest):
    """
    TL: messages.acceptUrlAuth  (0xb12c7125)
    Returns: UrlAuthResult

    write_allowed: flags.0?true
    peer: flags.1?InputPeer
    msg_id: flags.1?int
    button_id: flags.1?int
    url: flags.2?string
    """
    CONSTRUCTOR_ID = 0xb12c7125
    QUALNAME = 'messages.acceptUrlAuth'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('write_allowed', 'write_allowed', 'flags.0?true'),
        ('peer', 'peer', 'flags.1?InputPeer'),
        ('msg_id', 'msg_id', 'flags.1?int'),
        ('button_id', 'button_id', 'flags.1?int'),
        ('url', 'url', 'flags.2?string'),
    )
    _RESULT = 'UrlAuthResult'

    def __init__(self, write_allowed: bool = None, peer: 'TLObject' = None, msg_id: int = None, button_id: int = None, url: str = None):
        self.write_allowed = write_allowed
        self.peer = peer
        self.msg_id = msg_id
        self.button_id = button_id
        self.url = url


@register
class HidePeerSettingsBarRequest(TLRequest):
    """
    TL: messages.hidePeerSettingsBar  (0x4facb138)
    Returns: Bool

    peer: InputPeer
    """
    CONSTRUCTOR_ID = 0x4facb138
    QUALNAME = 'messages.hidePeerSettingsBar'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject'):
        self.peer = peer


@register
class GetScheduledHistoryRequest(TLRequest):
    """
    TL: messages.getScheduledHistory  (0xf516760b)
    Returns: messages.Messages

    peer: InputPeer
    hash: long
    """
    CONSTRUCTOR_ID = 0xf516760b
    QUALNAME = 'messages.getScheduledHistory'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'messages.Messages'

    def __init__(self, peer: 'TLObject', hash: int):
        self.peer = peer
        self.hash = hash


@register
class GetScheduledMessagesRequest(TLRequest):
    """
    TL: messages.getScheduledMessages  (0xbdbb0464)
    Returns: messages.Messages

    peer: InputPeer
    id: Vector<int>
    """
    CONSTRUCTOR_ID = 0xbdbb0464
    QUALNAME = 'messages.getScheduledMessages'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('id', 'id', 'Vector<int>'),
    )
    _RESULT = 'messages.Messages'

    def __init__(self, peer: 'TLObject', id: list):
        self.peer = peer
        self.id = id


@register
class SendScheduledMessagesRequest(TLRequest):
    """
    TL: messages.sendScheduledMessages  (0xbd38850a)
    Returns: Updates

    peer: InputPeer
    id: Vector<int>
    """
    CONSTRUCTOR_ID = 0xbd38850a
    QUALNAME = 'messages.sendScheduledMessages'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('id', 'id', 'Vector<int>'),
    )
    _RESULT = 'Updates'

    def __init__(self, peer: 'TLObject', id: list):
        self.peer = peer
        self.id = id


@register
class DeleteScheduledMessagesRequest(TLRequest):
    """
    TL: messages.deleteScheduledMessages  (0x59ae2b16)
    Returns: Updates

    peer: InputPeer
    id: Vector<int>
    """
    CONSTRUCTOR_ID = 0x59ae2b16
    QUALNAME = 'messages.deleteScheduledMessages'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('id', 'id', 'Vector<int>'),
    )
    _RESULT = 'Updates'

    def __init__(self, peer: 'TLObject', id: list):
        self.peer = peer
        self.id = id


@register
class GetPollVotesRequest(TLRequest):
    """
    TL: messages.getPollVotes  (0xb86e380e)
    Returns: messages.VotesList

    peer: InputPeer
    id: int
    option: flags.0?bytes
    offset: flags.1?string
    limit: int
    """
    CONSTRUCTOR_ID = 0xb86e380e
    QUALNAME = 'messages.getPollVotes'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('peer', 'peer', 'InputPeer'),
        ('id', 'id', 'int'),
        ('option', 'option', 'flags.0?bytes'),
        ('offset', 'offset', 'flags.1?string'),
        ('limit', 'limit', 'int'),
    )
    _RESULT = 'messages.VotesList'

    def __init__(self, peer: 'TLObject', id: int, limit: int, option: bytes = None, offset: str = None):
        self.peer = peer
        self.id = id
        self.option = option
        self.offset = offset
        self.limit = limit


@register
class ToggleStickerSetsRequest(TLRequest):
    """
    TL: messages.toggleStickerSets  (0xb5052fea)
    Returns: Bool

    uninstall: flags.0?true
    archive: flags.1?true
    unarchive: flags.2?true
    stickersets: Vector<InputStickerSet>
    """
    CONSTRUCTOR_ID = 0xb5052fea
    QUALNAME = 'messages.toggleStickerSets'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('uninstall', 'uninstall', 'flags.0?true'),
        ('archive', 'archive', 'flags.1?true'),
        ('unarchive', 'unarchive', 'flags.2?true'),
        ('stickersets', 'stickersets', 'Vector<InputStickerSet>'),
    )
    _RESULT = 'Bool'

    def __init__(self, stickersets: list, uninstall: bool = None, archive: bool = None, unarchive: bool = None):
        self.uninstall = uninstall
        self.archive = archive
        self.unarchive = unarchive
        self.stickersets = stickersets


@register
class GetDialogFiltersRequest(TLRequest):
    """
    TL: messages.getDialogFilters  (0xf19ed96d)
    Returns: Vector<DialogFilter>
    """
    CONSTRUCTOR_ID = 0xf19ed96d
    QUALNAME = 'messages.getDialogFilters'
    _PARAMS = (
    )
    _RESULT = 'Vector<DialogFilter>'

    def __init__(self):
        pass


@register
class GetSuggestedDialogFiltersRequest(TLRequest):
    """
    TL: messages.getSuggestedDialogFilters  (0xa29cd42c)
    Returns: Vector<DialogFilterSuggested>
    """
    CONSTRUCTOR_ID = 0xa29cd42c
    QUALNAME = 'messages.getSuggestedDialogFilters'
    _PARAMS = (
    )
    _RESULT = 'Vector<DialogFilterSuggested>'

    def __init__(self):
        pass


@register
class UpdateDialogFilterRequest(TLRequest):
    """
    TL: messages.updateDialogFilter  (0x1ad4a04a)
    Returns: Bool

    id: int
    filter: flags.0?DialogFilter
    """
    CONSTRUCTOR_ID = 0x1ad4a04a
    QUALNAME = 'messages.updateDialogFilter'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('id', 'id', 'int'),
        ('filter', 'filter', 'flags.0?DialogFilter'),
    )
    _RESULT = 'Bool'

    def __init__(self, id: int, filter: 'TLObject' = None):
        self.id = id
        self.filter = filter


@register
class UpdateDialogFiltersOrderRequest(TLRequest):
    """
    TL: messages.updateDialogFiltersOrder  (0xc563c1e4)
    Returns: Bool

    order: Vector<int>
    """
    CONSTRUCTOR_ID = 0xc563c1e4
    QUALNAME = 'messages.updateDialogFiltersOrder'
    _PARAMS = (
        ('order', 'order', 'Vector<int>'),
    )
    _RESULT = 'Bool'

    def __init__(self, order: list):
        self.order = order


@register
class GetOldFeaturedStickersRequest(TLRequest):
    """
    TL: messages.getOldFeaturedStickers  (0x7ed094a1)
    Returns: messages.FeaturedStickers

    offset: int
    limit: int
    hash: long
    """
    CONSTRUCTOR_ID = 0x7ed094a1
    QUALNAME = 'messages.getOldFeaturedStickers'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('limit', 'limit', 'int'),
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'messages.FeaturedStickers'

    def __init__(self, offset: int, limit: int, hash: int):
        self.offset = offset
        self.limit = limit
        self.hash = hash


@register
class GetRepliesRequest(TLRequest):
    """
    TL: messages.getReplies  (0x22ddd30c)
    Returns: messages.Messages

    peer: InputPeer
    msg_id: int
    offset_id: int
    offset_date: int
    add_offset: int
    limit: int
    max_id: int
    min_id: int
    hash: long
    """
    CONSTRUCTOR_ID = 0x22ddd30c
    QUALNAME = 'messages.getReplies'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('msg_id', 'msg_id', 'int'),
        ('offset_id', 'offset_id', 'int'),
        ('offset_date', 'offset_date', 'int'),
        ('add_offset', 'add_offset', 'int'),
        ('limit', 'limit', 'int'),
        ('max_id', 'max_id', 'int'),
        ('min_id', 'min_id', 'int'),
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'messages.Messages'

    def __init__(self, peer: 'TLObject', msg_id: int, offset_id: int, offset_date: int, add_offset: int, limit: int, max_id: int, min_id: int, hash: int):
        self.peer = peer
        self.msg_id = msg_id
        self.offset_id = offset_id
        self.offset_date = offset_date
        self.add_offset = add_offset
        self.limit = limit
        self.max_id = max_id
        self.min_id = min_id
        self.hash = hash


@register
class GetDiscussionMessageRequest(TLRequest):
    """
    TL: messages.getDiscussionMessage  (0x446972fd)
    Returns: messages.DiscussionMessage

    peer: InputPeer
    msg_id: int
    """
    CONSTRUCTOR_ID = 0x446972fd
    QUALNAME = 'messages.getDiscussionMessage'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('msg_id', 'msg_id', 'int'),
    )
    _RESULT = 'messages.DiscussionMessage'

    def __init__(self, peer: 'TLObject', msg_id: int):
        self.peer = peer
        self.msg_id = msg_id


@register
class ReadDiscussionRequest(TLRequest):
    """
    TL: messages.readDiscussion  (0xf731a9f4)
    Returns: Bool

    peer: InputPeer
    msg_id: int
    read_max_id: int
    """
    CONSTRUCTOR_ID = 0xf731a9f4
    QUALNAME = 'messages.readDiscussion'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('msg_id', 'msg_id', 'int'),
        ('read_max_id', 'read_max_id', 'int'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject', msg_id: int, read_max_id: int):
        self.peer = peer
        self.msg_id = msg_id
        self.read_max_id = read_max_id


@register
class UnpinAllMessagesRequest(TLRequest):
    """
    TL: messages.unpinAllMessages  (0xf025bc8b)
    Returns: messages.AffectedHistory

    peer: InputPeer
    """
    CONSTRUCTOR_ID = 0xf025bc8b
    QUALNAME = 'messages.unpinAllMessages'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
    )
    _RESULT = 'messages.AffectedHistory'

    def __init__(self, peer: 'TLObject'):
        self.peer = peer


@register
class DeleteChatRequest(TLRequest):
    """
    TL: messages.deleteChat  (0x5bd0ee50)
    Returns: Bool

    chat_id: long
    """
    CONSTRUCTOR_ID = 0x5bd0ee50
    QUALNAME = 'messages.deleteChat'
    _PARAMS = (
        ('chat_id', 'chat_id', 'long'),
    )
    _RESULT = 'Bool'

    def __init__(self, chat_id: int):
        self.chat_id = chat_id


@register
class DeletePhoneCallHistoryRequest(TLRequest):
    """
    TL: messages.deletePhoneCallHistory  (0xf9cbe409)
    Returns: messages.AffectedFoundMessages

    revoke: flags.0?true
    """
    CONSTRUCTOR_ID = 0xf9cbe409
    QUALNAME = 'messages.deletePhoneCallHistory'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('revoke', 'revoke', 'flags.0?true'),
    )
    _RESULT = 'messages.AffectedFoundMessages'

    def __init__(self, revoke: bool = None):
        self.revoke = revoke


@register
class CheckHistoryImportRequest(TLRequest):
    """
    TL: messages.checkHistoryImport  (0x43fe19f3)
    Returns: messages.HistoryImportParsed

    import_head: string
    """
    CONSTRUCTOR_ID = 0x43fe19f3
    QUALNAME = 'messages.checkHistoryImport'
    _PARAMS = (
        ('import_head', 'import_head', 'string'),
    )
    _RESULT = 'messages.HistoryImportParsed'

    def __init__(self, import_head: str):
        self.import_head = import_head


@register
class InitHistoryImportRequest(TLRequest):
    """
    TL: messages.initHistoryImport  (0x34090c3b)
    Returns: messages.HistoryImport

    peer: InputPeer
    file: InputFile
    media_count: int
    """
    CONSTRUCTOR_ID = 0x34090c3b
    QUALNAME = 'messages.initHistoryImport'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('file', 'file', 'InputFile'),
        ('media_count', 'media_count', 'int'),
    )
    _RESULT = 'messages.HistoryImport'

    def __init__(self, peer: 'TLObject', file: 'TLObject', media_count: int):
        self.peer = peer
        self.file = file
        self.media_count = media_count


@register
class UploadImportedMediaRequest(TLRequest):
    """
    TL: messages.uploadImportedMedia  (0x2a862092)
    Returns: MessageMedia

    peer: InputPeer
    import_id: long
    file_name: string
    media: InputMedia
    """
    CONSTRUCTOR_ID = 0x2a862092
    QUALNAME = 'messages.uploadImportedMedia'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('import_id', 'import_id', 'long'),
        ('file_name', 'file_name', 'string'),
        ('media', 'media', 'InputMedia'),
    )
    _RESULT = 'MessageMedia'

    def __init__(self, peer: 'TLObject', import_id: int, file_name: str, media: 'TLObject'):
        self.peer = peer
        self.import_id = import_id
        self.file_name = file_name
        self.media = media


@register
class StartHistoryImportRequest(TLRequest):
    """
    TL: messages.startHistoryImport  (0xb43df344)
    Returns: Bool

    peer: InputPeer
    import_id: long
    """
    CONSTRUCTOR_ID = 0xb43df344
    QUALNAME = 'messages.startHistoryImport'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('import_id', 'import_id', 'long'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject', import_id: int):
        self.peer = peer
        self.import_id = import_id


@register
class GetExportedChatInvitesRequest(TLRequest):
    """
    TL: messages.getExportedChatInvites  (0xa2b5a3f6)
    Returns: messages.ExportedChatInvites

    revoked: flags.3?true
    peer: InputPeer
    admin_id: InputUser
    offset_date: flags.2?int
    offset_link: flags.2?string
    limit: int
    """
    CONSTRUCTOR_ID = 0xa2b5a3f6
    QUALNAME = 'messages.getExportedChatInvites'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('revoked', 'revoked', 'flags.3?true'),
        ('peer', 'peer', 'InputPeer'),
        ('admin_id', 'admin_id', 'InputUser'),
        ('offset_date', 'offset_date', 'flags.2?int'),
        ('offset_link', 'offset_link', 'flags.2?string'),
        ('limit', 'limit', 'int'),
    )
    _RESULT = 'messages.ExportedChatInvites'

    def __init__(self, peer: 'TLObject', admin_id: 'TLObject', limit: int, revoked: bool = None, offset_date: int = None, offset_link: str = None):
        self.revoked = revoked
        self.peer = peer
        self.admin_id = admin_id
        self.offset_date = offset_date
        self.offset_link = offset_link
        self.limit = limit


@register
class GetExportedChatInviteRequest(TLRequest):
    """
    TL: messages.getExportedChatInvite  (0x73746f5c)
    Returns: messages.ExportedChatInvite

    peer: InputPeer
    link: string
    """
    CONSTRUCTOR_ID = 0x73746f5c
    QUALNAME = 'messages.getExportedChatInvite'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('link', 'link', 'string'),
    )
    _RESULT = 'messages.ExportedChatInvite'

    def __init__(self, peer: 'TLObject', link: str):
        self.peer = peer
        self.link = link


@register
class EditExportedChatInviteRequest(TLRequest):
    """
    TL: messages.editExportedChatInvite  (0x02e4ffbe)
    Returns: messages.ExportedChatInvite

    revoked: flags.2?true
    peer: InputPeer
    link: string
    expire_date: flags.0?int
    usage_limit: flags.1?int
    """
    CONSTRUCTOR_ID = 0x02e4ffbe
    QUALNAME = 'messages.editExportedChatInvite'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('revoked', 'revoked', 'flags.2?true'),
        ('peer', 'peer', 'InputPeer'),
        ('link', 'link', 'string'),
        ('expire_date', 'expire_date', 'flags.0?int'),
        ('usage_limit', 'usage_limit', 'flags.1?int'),
    )
    _RESULT = 'messages.ExportedChatInvite'

    def __init__(self, peer: 'TLObject', link: str, revoked: bool = None, expire_date: int = None, usage_limit: int = None):
        self.revoked = revoked
        self.peer = peer
        self.link = link
        self.expire_date = expire_date
        self.usage_limit = usage_limit


@register
class DeleteRevokedExportedChatInvitesRequest(TLRequest):
    """
    TL: messages.deleteRevokedExportedChatInvites  (0x56987bd5)
    Returns: Bool

    peer: InputPeer
    admin_id: InputUser
    """
    CONSTRUCTOR_ID = 0x56987bd5
    QUALNAME = 'messages.deleteRevokedExportedChatInvites'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('admin_id', 'admin_id', 'InputUser'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject', admin_id: 'TLObject'):
        self.peer = peer
        self.admin_id = admin_id


@register
class DeleteExportedChatInviteRequest(TLRequest):
    """
    TL: messages.deleteExportedChatInvite  (0xd464a42b)
    Returns: Bool

    peer: InputPeer
    link: string
    """
    CONSTRUCTOR_ID = 0xd464a42b
    QUALNAME = 'messages.deleteExportedChatInvite'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('link', 'link', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject', link: str):
        self.peer = peer
        self.link = link


@register
class GetAdminsWithInvitesRequest(TLRequest):
    """
    TL: messages.getAdminsWithInvites  (0x3920e6ef)
    Returns: messages.ChatAdminsWithInvites

    peer: InputPeer
    """
    CONSTRUCTOR_ID = 0x3920e6ef
    QUALNAME = 'messages.getAdminsWithInvites'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
    )
    _RESULT = 'messages.ChatAdminsWithInvites'

    def __init__(self, peer: 'TLObject'):
        self.peer = peer


@register
class GetChatInviteImportersRequest(TLRequest):
    """
    TL: messages.getChatInviteImporters  (0x26fb7289)
    Returns: messages.ChatInviteImporters

    peer: InputPeer
    link: string
    offset_date: int
    offset_user: InputUser
    limit: int
    """
    CONSTRUCTOR_ID = 0x26fb7289
    QUALNAME = 'messages.getChatInviteImporters'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('link', 'link', 'string'),
        ('offset_date', 'offset_date', 'int'),
        ('offset_user', 'offset_user', 'InputUser'),
        ('limit', 'limit', 'int'),
    )
    _RESULT = 'messages.ChatInviteImporters'

    def __init__(self, peer: 'TLObject', link: str, offset_date: int, offset_user: 'TLObject', limit: int):
        self.peer = peer
        self.link = link
        self.offset_date = offset_date
        self.offset_user = offset_user
        self.limit = limit


@register
class SetHistoryTTLRequest(TLRequest):
    """
    TL: messages.setHistoryTTL  (0xb80e5fe4)
    Returns: Updates

    peer: InputPeer
    period: int
    """
    CONSTRUCTOR_ID = 0xb80e5fe4
    QUALNAME = 'messages.setHistoryTTL'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('period', 'period', 'int'),
    )
    _RESULT = 'Updates'

    def __init__(self, peer: 'TLObject', period: int):
        self.peer = peer
        self.period = period


@register
class CheckHistoryImportPeerRequest(TLRequest):
    """
    TL: messages.checkHistoryImportPeer  (0x5dc60f03)
    Returns: messages.CheckedHistoryImportPeer

    peer: InputPeer
    """
    CONSTRUCTOR_ID = 0x5dc60f03
    QUALNAME = 'messages.checkHistoryImportPeer'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
    )
    _RESULT = 'messages.CheckedHistoryImportPeer'

    def __init__(self, peer: 'TLObject'):
        self.peer = peer


@register
class SetChatThemeRequest(TLRequest):
    """
    TL: messages.setChatTheme  (0xe63be13f)
    Returns: Updates

    peer: InputPeer
    emoticon: string
    """
    CONSTRUCTOR_ID = 0xe63be13f
    QUALNAME = 'messages.setChatTheme'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('emoticon', 'emoticon', 'string'),
    )
    _RESULT = 'Updates'

    def __init__(self, peer: 'TLObject', emoticon: str):
        self.peer = peer
        self.emoticon = emoticon


@register
class GetMessageReadParticipantsRequest(TLRequest):
    """
    TL: messages.getMessageReadParticipants  (0x2c6f97b7)
    Returns: Vector<long>

    peer: InputPeer
    msg_id: int
    """
    CONSTRUCTOR_ID = 0x2c6f97b7
    QUALNAME = 'messages.getMessageReadParticipants'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('msg_id', 'msg_id', 'int'),
    )
    _RESULT = 'Vector<long>'

    def __init__(self, peer: 'TLObject', msg_id: int):
        self.peer = peer
        self.msg_id = msg_id


@register
class RequestWebViewRequest(TLRequest):
    """
    TL: messages.requestWebView  (0x269dc2c1)
    Returns: WebViewResult

    from_bot_menu: flags.4?true
    silent: flags.5?true
    peer: InputPeer
    bot: InputUser
    url: flags.1?string
    start_param: flags.3?string
    theme_params: flags.2?DataJSON
    platform: string
    reply_to: flags.0?InputReplyTo
    send_as: flags.13?InputPeer
    """
    CONSTRUCTOR_ID = 0x269dc2c1
    QUALNAME = 'messages.requestWebView'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('from_bot_menu', 'from_bot_menu', 'flags.4?true'),
        ('silent', 'silent', 'flags.5?true'),
        ('peer', 'peer', 'InputPeer'),
        ('bot', 'bot', 'InputUser'),
        ('url', 'url', 'flags.1?string'),
        ('start_param', 'start_param', 'flags.3?string'),
        ('theme_params', 'theme_params', 'flags.2?DataJSON'),
        ('platform', 'platform', 'string'),
        ('reply_to', 'reply_to', 'flags.0?InputReplyTo'),
        ('send_as', 'send_as', 'flags.13?InputPeer'),
    )
    _RESULT = 'WebViewResult'

    def __init__(self, peer: 'TLObject', bot: 'TLObject', platform: str, from_bot_menu: bool = None, silent: bool = None, url: str = None, start_param: str = None, theme_params: 'TLObject' = None, reply_to: 'TLObject' = None, send_as: 'TLObject' = None):
        self.from_bot_menu = from_bot_menu
        self.silent = silent
        self.peer = peer
        self.bot = bot
        self.url = url
        self.start_param = start_param
        self.theme_params = theme_params
        self.platform = platform
        self.reply_to = reply_to
        self.send_as = send_as


@register
class ProlongWebViewRequest(TLRequest):
    """
    TL: messages.prolongWebView  (0xb0d81a83)
    Returns: Bool

    silent: flags.5?true
    peer: InputPeer
    bot: InputUser
    query_id: long
    reply_to: flags.0?InputReplyTo
    send_as: flags.13?InputPeer
    """
    CONSTRUCTOR_ID = 0xb0d81a83
    QUALNAME = 'messages.prolongWebView'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('silent', 'silent', 'flags.5?true'),
        ('peer', 'peer', 'InputPeer'),
        ('bot', 'bot', 'InputUser'),
        ('query_id', 'query_id', 'long'),
        ('reply_to', 'reply_to', 'flags.0?InputReplyTo'),
        ('send_as', 'send_as', 'flags.13?InputPeer'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject', bot: 'TLObject', query_id: int, silent: bool = None, reply_to: 'TLObject' = None, send_as: 'TLObject' = None):
        self.silent = silent
        self.peer = peer
        self.bot = bot
        self.query_id = query_id
        self.reply_to = reply_to
        self.send_as = send_as


@register
class RequestSimpleWebViewRequest(TLRequest):
    """
    TL: messages.requestSimpleWebView  (0x413a3e73)
    Returns: WebViewResult

    from_switch_webview: flags.1?true
    from_side_menu: flags.2?true
    compact: flags.7?true
    fullscreen: flags.8?true
    bot: InputUser
    url: flags.3?string
    start_param: flags.4?string
    theme_params: flags.0?DataJSON
    platform: string
    """
    CONSTRUCTOR_ID = 0x413a3e73
    QUALNAME = 'messages.requestSimpleWebView'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('from_switch_webview', 'from_switch_webview', 'flags.1?true'),
        ('from_side_menu', 'from_side_menu', 'flags.2?true'),
        ('compact', 'compact', 'flags.7?true'),
        ('fullscreen', 'fullscreen', 'flags.8?true'),
        ('bot', 'bot', 'InputUser'),
        ('url', 'url', 'flags.3?string'),
        ('start_param', 'start_param', 'flags.4?string'),
        ('theme_params', 'theme_params', 'flags.0?DataJSON'),
        ('platform', 'platform', 'string'),
    )
    _RESULT = 'WebViewResult'

    def __init__(self, bot: 'TLObject', platform: str, from_switch_webview: bool = None, from_side_menu: bool = None, compact: bool = None, fullscreen: bool = None, url: str = None, start_param: str = None, theme_params: 'TLObject' = None):
        self.from_switch_webview = from_switch_webview
        self.from_side_menu = from_side_menu
        self.compact = compact
        self.fullscreen = fullscreen
        self.bot = bot
        self.url = url
        self.start_param = start_param
        self.theme_params = theme_params
        self.platform = platform


@register
class RequestMainWebViewRequest(TLRequest):
    """
    TL: messages.requestMainWebView  (0xc9e01e7b)
    Returns: WebViewResult

    compact: flags.7?true
    fullscreen: flags.8?true
    peer: InputPeer
    bot: InputUser
    start_param: flags.1?string
    theme_params: flags.0?DataJSON
    platform: string
    """
    CONSTRUCTOR_ID = 0xc9e01e7b
    QUALNAME = 'messages.requestMainWebView'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('compact', 'compact', 'flags.7?true'),
        ('fullscreen', 'fullscreen', 'flags.8?true'),
        ('peer', 'peer', 'InputPeer'),
        ('bot', 'bot', 'InputUser'),
        ('start_param', 'start_param', 'flags.1?string'),
        ('theme_params', 'theme_params', 'flags.0?DataJSON'),
        ('platform', 'platform', 'string'),
    )
    _RESULT = 'WebViewResult'

    def __init__(self, peer: 'TLObject', bot: 'TLObject', platform: str, compact: bool = None, fullscreen: bool = None, start_param: str = None, theme_params: 'TLObject' = None):
        self.compact = compact
        self.fullscreen = fullscreen
        self.peer = peer
        self.bot = bot
        self.start_param = start_param
        self.theme_params = theme_params
        self.platform = platform


@register
class SendWebViewResultMessageRequest(TLRequest):
    """
    TL: messages.sendWebViewResultMessage  (0x0a4314f5)
    Returns: WebViewMessageSent

    bot_query_id: string
    result: InputBotInlineResult
    """
    CONSTRUCTOR_ID = 0x0a4314f5
    QUALNAME = 'messages.sendWebViewResultMessage'
    _PARAMS = (
        ('bot_query_id', 'bot_query_id', 'string'),
        ('result', 'result', 'InputBotInlineResult'),
    )
    _RESULT = 'WebViewMessageSent'

    def __init__(self, bot_query_id: str, result: 'TLObject'):
        self.bot_query_id = bot_query_id
        self.result = result


@register
class SendWebViewDataRequest(TLRequest):
    """
    TL: messages.sendWebViewData  (0xdc0242c8)
    Returns: Updates

    bot: InputUser
    random_id: long
    button_text: string
    data: string
    """
    CONSTRUCTOR_ID = 0xdc0242c8
    QUALNAME = 'messages.sendWebViewData'
    _PARAMS = (
        ('bot', 'bot', 'InputUser'),
        ('random_id', 'random_id', 'long'),
        ('button_text', 'button_text', 'string'),
        ('data', 'data', 'string'),
    )
    _RESULT = 'Updates'

    def __init__(self, bot: 'TLObject', button_text: str, data: str, random_id: int = None):
        self.bot = bot
        self.random_id = random_id if random_id is not None else generate_random_long()
        self.button_text = button_text
        self.data = data


@register
class GetTopReactionsRequest(TLRequest):
    """
    TL: messages.getTopReactions  (0xbb8125ba)
    Returns: messages.Reactions

    limit: int
    hash: long
    """
    CONSTRUCTOR_ID = 0xbb8125ba
    QUALNAME = 'messages.getTopReactions'
    _PARAMS = (
        ('limit', 'limit', 'int'),
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'messages.Reactions'

    def __init__(self, limit: int, hash: int):
        self.limit = limit
        self.hash = hash


@register
class GetRecentReactionsRequest(TLRequest):
    """
    TL: messages.getRecentReactions  (0x39461db2)
    Returns: messages.Reactions

    limit: int
    hash: long
    """
    CONSTRUCTOR_ID = 0x39461db2
    QUALNAME = 'messages.getRecentReactions'
    _PARAMS = (
        ('limit', 'limit', 'int'),
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'messages.Reactions'

    def __init__(self, limit: int, hash: int):
        self.limit = limit
        self.hash = hash


@register
class GetDefaultTagReactionsRequest(TLRequest):
    """
    TL: messages.getDefaultTagReactions  (0xbdf93428)
    Returns: messages.Reactions

    hash: long
    """
    CONSTRUCTOR_ID = 0xbdf93428
    QUALNAME = 'messages.getDefaultTagReactions'
    _PARAMS = (
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'messages.Reactions'

    def __init__(self, hash: int):
        self.hash = hash


@register
class ToggleNoForwardsRequest(TLRequest):
    """
    TL: messages.toggleNoForwards  (0xb11eafa2)
    Returns: Updates

    peer: InputPeer
    enabled: Bool
    """
    CONSTRUCTOR_ID = 0xb11eafa2
    QUALNAME = 'messages.toggleNoForwards'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('enabled', 'enabled', 'Bool'),
    )
    _RESULT = 'Updates'

    def __init__(self, peer: 'TLObject', enabled: bool):
        self.peer = peer
        self.enabled = enabled


@register
class GetBotAppRequest(TLRequest):
    """
    TL: messages.getBotApp  (0x34fdc5c3)
    Returns: messages.BotApp

    app: InputBotApp
    hash: long
    """
    CONSTRUCTOR_ID = 0x34fdc5c3
    QUALNAME = 'messages.getBotApp'
    _PARAMS = (
        ('app', 'app', 'InputBotApp'),
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'messages.BotApp'

    def __init__(self, app: 'TLObject', hash: int):
        self.app = app
        self.hash = hash


@register
class RequestAppWebViewRequest(TLRequest):
    """
    TL: messages.requestAppWebView  (0x8c5a3b3c)
    Returns: AppWebViewResult

    write_allowed: flags.0?true
    peer: InputPeer
    app: InputBotApp
    start_param: flags.1?string
    theme_params: flags.2?DataJSON
    platform: string
    """
    CONSTRUCTOR_ID = 0x8c5a3b3c
    QUALNAME = 'messages.requestAppWebView'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('write_allowed', 'write_allowed', 'flags.0?true'),
        ('peer', 'peer', 'InputPeer'),
        ('app', 'app', 'InputBotApp'),
        ('start_param', 'start_param', 'flags.1?string'),
        ('theme_params', 'theme_params', 'flags.2?DataJSON'),
        ('platform', 'platform', 'string'),
    )
    _RESULT = 'AppWebViewResult'

    def __init__(self, peer: 'TLObject', app: 'TLObject', platform: str, write_allowed: bool = None, start_param: str = None, theme_params: 'TLObject' = None):
        self.write_allowed = write_allowed
        self.peer = peer
        self.app = app
        self.start_param = start_param
        self.theme_params = theme_params
        self.platform = platform
