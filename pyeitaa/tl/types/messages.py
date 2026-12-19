"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, register


@register
class Dialogs(TLObject):
    """
    TL: messages.dialogs  (0x15ba6c40)
    Type: messages.Dialogs

    dialogs: Vector<Dialog>
    messages: Vector<Message>
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x15ba6c40
    QUALNAME = 'messages.dialogs'
    _PARAMS = (
        ('dialogs', 'dialogs', 'Vector<Dialog>'),
        ('messages', 'messages', 'Vector<Message>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, dialogs: list, messages: list, chats: list, users: list):
        self.dialogs = dialogs
        self.messages = messages
        self.chats = chats
        self.users = users


@register
class DialogsSlice(TLObject):
    """
    TL: messages.dialogsSlice  (0x71e094f3)
    Type: messages.Dialogs

    count: int
    dialogs: Vector<Dialog>
    messages: Vector<Message>
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x71e094f3
    QUALNAME = 'messages.dialogsSlice'
    _PARAMS = (
        ('count', 'count', 'int'),
        ('dialogs', 'dialogs', 'Vector<Dialog>'),
        ('messages', 'messages', 'Vector<Message>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, count: int, dialogs: list, messages: list, chats: list, users: list):
        self.count = count
        self.dialogs = dialogs
        self.messages = messages
        self.chats = chats
        self.users = users


@register
class DialogsNotModified(TLObject):
    """
    TL: messages.dialogsNotModified  (0xf0e3e596)
    Type: messages.Dialogs

    count: int
    """
    CONSTRUCTOR_ID = 0xf0e3e596
    QUALNAME = 'messages.dialogsNotModified'
    _PARAMS = (
        ('count', 'count', 'int'),
    )

    def __init__(self, count: int):
        self.count = count


@register
class Messages(TLObject):
    """
    TL: messages.messages  (0x8c718e87)
    Type: messages.Messages

    messages: Vector<Message>
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x8c718e87
    QUALNAME = 'messages.messages'
    _PARAMS = (
        ('messages', 'messages', 'Vector<Message>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, messages: list, chats: list, users: list):
        self.messages = messages
        self.chats = chats
        self.users = users


@register
class MessagesSlice(TLObject):
    """
    TL: messages.messagesSlice  (0x3a54685e)
    Type: messages.Messages

    inexact: flags.1?true
    count: int
    next_rate: flags.0?int
    offset_id_offset: flags.2?int
    messages: Vector<Message>
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x3a54685e
    QUALNAME = 'messages.messagesSlice'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('inexact', 'inexact', 'flags.1?true'),
        ('count', 'count', 'int'),
        ('next_rate', 'next_rate', 'flags.0?int'),
        ('offset_id_offset', 'offset_id_offset', 'flags.2?int'),
        ('messages', 'messages', 'Vector<Message>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, count: int, messages: list, chats: list, users: list, inexact: bool = None, next_rate: int = None, offset_id_offset: int = None):
        self.inexact = inexact
        self.count = count
        self.next_rate = next_rate
        self.offset_id_offset = offset_id_offset
        self.messages = messages
        self.chats = chats
        self.users = users


@register
class ChannelMessages(TLObject):
    """
    TL: messages.channelMessages  (0x64479808)
    Type: messages.Messages

    inexact: flags.1?true
    pts: int
    count: int
    offset_id_offset: flags.2?int
    messages: Vector<Message>
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x64479808
    QUALNAME = 'messages.channelMessages'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('inexact', 'inexact', 'flags.1?true'),
        ('pts', 'pts', 'int'),
        ('count', 'count', 'int'),
        ('offset_id_offset', 'offset_id_offset', 'flags.2?int'),
        ('messages', 'messages', 'Vector<Message>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, pts: int, count: int, messages: list, chats: list, users: list, inexact: bool = None, offset_id_offset: int = None):
        self.inexact = inexact
        self.pts = pts
        self.count = count
        self.offset_id_offset = offset_id_offset
        self.messages = messages
        self.chats = chats
        self.users = users


@register
class MessagesNotModified(TLObject):
    """
    TL: messages.messagesNotModified  (0x74535f21)
    Type: messages.Messages

    count: int
    """
    CONSTRUCTOR_ID = 0x74535f21
    QUALNAME = 'messages.messagesNotModified'
    _PARAMS = (
        ('count', 'count', 'int'),
    )

    def __init__(self, count: int):
        self.count = count


@register
class Chats(TLObject):
    """
    TL: messages.chats  (0x64ff9fd5)
    Type: messages.Chats

    chats: Vector<Chat>
    """
    CONSTRUCTOR_ID = 0x64ff9fd5
    QUALNAME = 'messages.chats'
    _PARAMS = (
        ('chats', 'chats', 'Vector<Chat>'),
    )

    def __init__(self, chats: list):
        self.chats = chats


@register
class ChatsSlice(TLObject):
    """
    TL: messages.chatsSlice  (0x9cd81144)
    Type: messages.Chats

    count: int
    chats: Vector<Chat>
    """
    CONSTRUCTOR_ID = 0x9cd81144
    QUALNAME = 'messages.chatsSlice'
    _PARAMS = (
        ('count', 'count', 'int'),
        ('chats', 'chats', 'Vector<Chat>'),
    )

    def __init__(self, count: int, chats: list):
        self.count = count
        self.chats = chats


@register
class ChatFull(TLObject):
    """
    TL: messages.chatFull  (0xe5d7d19c)
    Type: messages.ChatFull

    full_chat: ChatFull
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0xe5d7d19c
    QUALNAME = 'messages.chatFull'
    _PARAMS = (
        ('full_chat', 'full_chat', 'ChatFull'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, full_chat: 'TLObject', chats: list, users: list):
        self.full_chat = full_chat
        self.chats = chats
        self.users = users


@register
class AffectedHistory(TLObject):
    """
    TL: messages.affectedHistory  (0xb45c69d1)
    Type: messages.AffectedHistory

    pts: int
    pts_count: int
    offset: int
    """
    CONSTRUCTOR_ID = 0xb45c69d1
    QUALNAME = 'messages.affectedHistory'
    _PARAMS = (
        ('pts', 'pts', 'int'),
        ('pts_count', 'pts_count', 'int'),
        ('offset', 'offset', 'int'),
    )

    def __init__(self, pts: int, pts_count: int, offset: int):
        self.pts = pts
        self.pts_count = pts_count
        self.offset = offset


@register
class DhConfigNotModified(TLObject):
    """
    TL: messages.dhConfigNotModified  (0xc0e24635)
    Type: messages.DhConfig

    random: bytes
    """
    CONSTRUCTOR_ID = 0xc0e24635
    QUALNAME = 'messages.dhConfigNotModified'
    _PARAMS = (
        ('random', 'random', 'bytes'),
    )

    def __init__(self, random: bytes):
        self.random = random


@register
class DhConfig(TLObject):
    """
    TL: messages.dhConfig  (0x2c221edd)
    Type: messages.DhConfig

    g: int
    p: bytes
    version: int
    random: bytes
    """
    CONSTRUCTOR_ID = 0x2c221edd
    QUALNAME = 'messages.dhConfig'
    _PARAMS = (
        ('g', 'g', 'int'),
        ('p', 'p', 'bytes'),
        ('version', 'version', 'int'),
        ('random', 'random', 'bytes'),
    )

    def __init__(self, g: int, p: bytes, version: int, random: bytes):
        self.g = g
        self.p = p
        self.version = version
        self.random = random


@register
class SentEncryptedMessage(TLObject):
    """
    TL: messages.sentEncryptedMessage  (0x560f8935)
    Type: messages.SentEncryptedMessage

    date: int
    """
    CONSTRUCTOR_ID = 0x560f8935
    QUALNAME = 'messages.sentEncryptedMessage'
    _PARAMS = (
        ('date', 'date', 'int'),
    )

    def __init__(self, date: int):
        self.date = date


@register
class SentEncryptedFile(TLObject):
    """
    TL: messages.sentEncryptedFile  (0x9493ff32)
    Type: messages.SentEncryptedMessage

    date: int
    file: EncryptedFile
    """
    CONSTRUCTOR_ID = 0x9493ff32
    QUALNAME = 'messages.sentEncryptedFile'
    _PARAMS = (
        ('date', 'date', 'int'),
        ('file', 'file', 'EncryptedFile'),
    )

    def __init__(self, date: int, file: 'TLObject'):
        self.date = date
        self.file = file


@register
class StickersNotModified(TLObject):
    """
    TL: messages.stickersNotModified  (0xf1749a22)
    Type: messages.Stickers
    """
    CONSTRUCTOR_ID = 0xf1749a22
    QUALNAME = 'messages.stickersNotModified'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class Stickers(TLObject):
    """
    TL: messages.stickers  (0x30a6ec7e)
    Type: messages.Stickers

    hash: long
    stickers: Vector<Document>
    """
    CONSTRUCTOR_ID = 0x30a6ec7e
    QUALNAME = 'messages.stickers'
    _PARAMS = (
        ('hash', 'hash', 'long'),
        ('stickers', 'stickers', 'Vector<Document>'),
    )

    def __init__(self, hash: int, stickers: list):
        self.hash = hash
        self.stickers = stickers


@register
class AllStickersNotModified(TLObject):
    """
    TL: messages.allStickersNotModified  (0xe86602c3)
    Type: messages.AllStickers
    """
    CONSTRUCTOR_ID = 0xe86602c3
    QUALNAME = 'messages.allStickersNotModified'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class AllStickers(TLObject):
    """
    TL: messages.allStickers  (0xcdbbcebb)
    Type: messages.AllStickers

    hash: long
    sets: Vector<StickerSet>
    """
    CONSTRUCTOR_ID = 0xcdbbcebb
    QUALNAME = 'messages.allStickers'
    _PARAMS = (
        ('hash', 'hash', 'long'),
        ('sets', 'sets', 'Vector<StickerSet>'),
    )

    def __init__(self, hash: int, sets: list):
        self.hash = hash
        self.sets = sets


@register
class AffectedMessages(TLObject):
    """
    TL: messages.affectedMessages  (0x84d19185)
    Type: messages.AffectedMessages

    pts: int
    pts_count: int
    """
    CONSTRUCTOR_ID = 0x84d19185
    QUALNAME = 'messages.affectedMessages'
    _PARAMS = (
        ('pts', 'pts', 'int'),
        ('pts_count', 'pts_count', 'int'),
    )

    def __init__(self, pts: int, pts_count: int):
        self.pts = pts
        self.pts_count = pts_count


@register
class StickerSet(TLObject):
    """
    TL: messages.stickerSet  (0xb60a24a6)
    Type: messages.StickerSet

    set: StickerSet
    packs: Vector<StickerPack>
    documents: Vector<Document>
    """
    CONSTRUCTOR_ID = 0xb60a24a6
    QUALNAME = 'messages.stickerSet'
    _PARAMS = (
        ('set', 'set', 'StickerSet'),
        ('packs', 'packs', 'Vector<StickerPack>'),
        ('documents', 'documents', 'Vector<Document>'),
    )

    def __init__(self, set: 'TLObject', packs: list, documents: list):
        self.set = set
        self.packs = packs
        self.documents = documents


@register
class AltStickerSet(TLObject):
    """
    TL: messages.stickerSet  (0x6e153f16)
    Type: messages.StickerSet

    set: StickerSet
    packs: Vector<StickerPack>
    keywords: Vector<StickerKeyword>
    documents: Vector<Document>
    """
    CONSTRUCTOR_ID = 0x6e153f16
    QUALNAME = 'messages.stickerSet'
    _PARAMS = (
        ('set', 'set', 'StickerSet'),
        ('packs', 'packs', 'Vector<StickerPack>'),
        ('keywords', 'keywords', 'Vector<StickerKeyword>'),
        ('documents', 'documents', 'Vector<Document>'),
    )

    def __init__(self, set: 'TLObject', packs: list, keywords: list, documents: list):
        self.set = set
        self.packs = packs
        self.keywords = keywords
        self.documents = documents


@register
class SavedGifsNotModified(TLObject):
    """
    TL: messages.savedGifsNotModified  (0xe8025ca2)
    Type: messages.SavedGifs
    """
    CONSTRUCTOR_ID = 0xe8025ca2
    QUALNAME = 'messages.savedGifsNotModified'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SavedGifs(TLObject):
    """
    TL: messages.savedGifs  (0x84a02a0d)
    Type: messages.SavedGifs

    hash: long
    gifs: Vector<Document>
    """
    CONSTRUCTOR_ID = 0x84a02a0d
    QUALNAME = 'messages.savedGifs'
    _PARAMS = (
        ('hash', 'hash', 'long'),
        ('gifs', 'gifs', 'Vector<Document>'),
    )

    def __init__(self, hash: int, gifs: list):
        self.hash = hash
        self.gifs = gifs


@register
class BotResults(TLObject):
    """
    TL: messages.botResults  (0x947ca848)
    Type: messages.BotResults

    gallery: flags.0?true
    query_id: long
    next_offset: flags.1?string
    switch_pm: flags.2?InlineBotSwitchPM
    results: Vector<BotInlineResult>
    cache_time: int
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x947ca848
    QUALNAME = 'messages.botResults'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('gallery', 'gallery', 'flags.0?true'),
        ('query_id', 'query_id', 'long'),
        ('next_offset', 'next_offset', 'flags.1?string'),
        ('switch_pm', 'switch_pm', 'flags.2?InlineBotSwitchPM'),
        ('results', 'results', 'Vector<BotInlineResult>'),
        ('cache_time', 'cache_time', 'int'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, query_id: int, results: list, cache_time: int, users: list, gallery: bool = None, next_offset: str = None, switch_pm: 'TLObject' = None):
        self.gallery = gallery
        self.query_id = query_id
        self.next_offset = next_offset
        self.switch_pm = switch_pm
        self.results = results
        self.cache_time = cache_time
        self.users = users


@register
class BotCallbackAnswer(TLObject):
    """
    TL: messages.botCallbackAnswer  (0x36585ea4)
    Type: messages.BotCallbackAnswer

    alert: flags.1?true
    has_url: flags.3?true
    native_ui: flags.4?true
    message: flags.0?string
    url: flags.2?string
    cache_time: int
    """
    CONSTRUCTOR_ID = 0x36585ea4
    QUALNAME = 'messages.botCallbackAnswer'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('alert', 'alert', 'flags.1?true'),
        ('has_url', 'has_url', 'flags.3?true'),
        ('native_ui', 'native_ui', 'flags.4?true'),
        ('message', 'message', 'flags.0?string'),
        ('url', 'url', 'flags.2?string'),
        ('cache_time', 'cache_time', 'int'),
    )

    def __init__(self, cache_time: int, alert: bool = None, has_url: bool = None, native_ui: bool = None, message: str = None, url: str = None):
        self.alert = alert
        self.has_url = has_url
        self.native_ui = native_ui
        self.message = message
        self.url = url
        self.cache_time = cache_time


@register
class MessageEditData(TLObject):
    """
    TL: messages.messageEditData  (0x26b5dde6)
    Type: messages.MessageEditData

    caption: flags.0?true
    """
    CONSTRUCTOR_ID = 0x26b5dde6
    QUALNAME = 'messages.messageEditData'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('caption', 'caption', 'flags.0?true'),
    )

    def __init__(self, caption: bool = None):
        self.caption = caption


@register
class PeerDialogs(TLObject):
    """
    TL: messages.peerDialogs  (0x3371c354)
    Type: messages.PeerDialogs

    dialogs: Vector<Dialog>
    messages: Vector<Message>
    chats: Vector<Chat>
    users: Vector<User>
    state: updates.State
    """
    CONSTRUCTOR_ID = 0x3371c354
    QUALNAME = 'messages.peerDialogs'
    _PARAMS = (
        ('dialogs', 'dialogs', 'Vector<Dialog>'),
        ('messages', 'messages', 'Vector<Message>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
        ('state', 'state', 'updates.State'),
    )

    def __init__(self, dialogs: list, messages: list, chats: list, users: list, state: 'TLObject'):
        self.dialogs = dialogs
        self.messages = messages
        self.chats = chats
        self.users = users
        self.state = state


@register
class FeaturedStickersNotModified(TLObject):
    """
    TL: messages.featuredStickersNotModified  (0xc6dc0c66)
    Type: messages.FeaturedStickers

    count: int
    """
    CONSTRUCTOR_ID = 0xc6dc0c66
    QUALNAME = 'messages.featuredStickersNotModified'
    _PARAMS = (
        ('count', 'count', 'int'),
    )

    def __init__(self, count: int):
        self.count = count


@register
class FeaturedStickers(TLObject):
    """
    TL: messages.featuredStickers  (0x84c02310)
    Type: messages.FeaturedStickers

    hash: long
    count: int
    sets: Vector<StickerSetCovered>
    unread: Vector<long>
    """
    CONSTRUCTOR_ID = 0x84c02310
    QUALNAME = 'messages.featuredStickers'
    _PARAMS = (
        ('hash', 'hash', 'long'),
        ('count', 'count', 'int'),
        ('sets', 'sets', 'Vector<StickerSetCovered>'),
        ('unread', 'unread', 'Vector<long>'),
    )

    def __init__(self, hash: int, count: int, sets: list, unread: list):
        self.hash = hash
        self.count = count
        self.sets = sets
        self.unread = unread


@register
class RecentStickersNotModified(TLObject):
    """
    TL: messages.recentStickersNotModified  (0x0b17f890)
    Type: messages.RecentStickers
    """
    CONSTRUCTOR_ID = 0x0b17f890
    QUALNAME = 'messages.recentStickersNotModified'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class RecentStickers(TLObject):
    """
    TL: messages.recentStickers  (0x88d37c56)
    Type: messages.RecentStickers

    hash: long
    packs: Vector<StickerPack>
    stickers: Vector<Document>
    dates: Vector<int>
    """
    CONSTRUCTOR_ID = 0x88d37c56
    QUALNAME = 'messages.recentStickers'
    _PARAMS = (
        ('hash', 'hash', 'long'),
        ('packs', 'packs', 'Vector<StickerPack>'),
        ('stickers', 'stickers', 'Vector<Document>'),
        ('dates', 'dates', 'Vector<int>'),
    )

    def __init__(self, hash: int, packs: list, stickers: list, dates: list):
        self.hash = hash
        self.packs = packs
        self.stickers = stickers
        self.dates = dates


@register
class ArchivedStickers(TLObject):
    """
    TL: messages.archivedStickers  (0x4fcba9c8)
    Type: messages.ArchivedStickers

    count: int
    sets: Vector<StickerSetCovered>
    """
    CONSTRUCTOR_ID = 0x4fcba9c8
    QUALNAME = 'messages.archivedStickers'
    _PARAMS = (
        ('count', 'count', 'int'),
        ('sets', 'sets', 'Vector<StickerSetCovered>'),
    )

    def __init__(self, count: int, sets: list):
        self.count = count
        self.sets = sets


@register
class StickerSetInstallResultSuccess(TLObject):
    """
    TL: messages.stickerSetInstallResultSuccess  (0x38641628)
    Type: messages.StickerSetInstallResult
    """
    CONSTRUCTOR_ID = 0x38641628
    QUALNAME = 'messages.stickerSetInstallResultSuccess'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class StickerSetInstallResultArchive(TLObject):
    """
    TL: messages.stickerSetInstallResultArchive  (0x35e410a8)
    Type: messages.StickerSetInstallResult

    sets: Vector<StickerSetCovered>
    """
    CONSTRUCTOR_ID = 0x35e410a8
    QUALNAME = 'messages.stickerSetInstallResultArchive'
    _PARAMS = (
        ('sets', 'sets', 'Vector<StickerSetCovered>'),
    )

    def __init__(self, sets: list):
        self.sets = sets


@register
class HighScores(TLObject):
    """
    TL: messages.highScores  (0x9a3bfd99)
    Type: messages.HighScores

    scores: Vector<HighScore>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x9a3bfd99
    QUALNAME = 'messages.highScores'
    _PARAMS = (
        ('scores', 'scores', 'Vector<HighScore>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, scores: list, users: list):
        self.scores = scores
        self.users = users


@register
class FavedStickersNotModified(TLObject):
    """
    TL: messages.favedStickersNotModified  (0x9e8fa6d3)
    Type: messages.FavedStickers
    """
    CONSTRUCTOR_ID = 0x9e8fa6d3
    QUALNAME = 'messages.favedStickersNotModified'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class FavedStickers(TLObject):
    """
    TL: messages.favedStickers  (0x2cb51097)
    Type: messages.FavedStickers

    hash: long
    packs: Vector<StickerPack>
    stickers: Vector<Document>
    """
    CONSTRUCTOR_ID = 0x2cb51097
    QUALNAME = 'messages.favedStickers'
    _PARAMS = (
        ('hash', 'hash', 'long'),
        ('packs', 'packs', 'Vector<StickerPack>'),
        ('stickers', 'stickers', 'Vector<Document>'),
    )

    def __init__(self, hash: int, packs: list, stickers: list):
        self.hash = hash
        self.packs = packs
        self.stickers = stickers


@register
class FoundStickerSetsNotModified(TLObject):
    """
    TL: messages.foundStickerSetsNotModified  (0x0d54b65d)
    Type: messages.FoundStickerSets
    """
    CONSTRUCTOR_ID = 0x0d54b65d
    QUALNAME = 'messages.foundStickerSetsNotModified'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class FoundStickerSets(TLObject):
    """
    TL: messages.foundStickerSets  (0x8af09dd2)
    Type: messages.FoundStickerSets

    hash: long
    sets: Vector<StickerSetCovered>
    """
    CONSTRUCTOR_ID = 0x8af09dd2
    QUALNAME = 'messages.foundStickerSets'
    _PARAMS = (
        ('hash', 'hash', 'long'),
        ('sets', 'sets', 'Vector<StickerSetCovered>'),
    )

    def __init__(self, hash: int, sets: list):
        self.hash = hash
        self.sets = sets


@register
class SearchCounter(TLObject):
    """
    TL: messages.searchCounter  (0xe844ebff)
    Type: messages.SearchCounter

    inexact: flags.1?true
    filter: MessagesFilter
    count: int
    """
    CONSTRUCTOR_ID = 0xe844ebff
    QUALNAME = 'messages.searchCounter'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('inexact', 'inexact', 'flags.1?true'),
        ('filter', 'filter', 'MessagesFilter'),
        ('count', 'count', 'int'),
    )

    def __init__(self, filter: 'TLObject', count: int, inexact: bool = None):
        self.inexact = inexact
        self.filter = filter
        self.count = count


@register
class InactiveChats(TLObject):
    """
    TL: messages.inactiveChats  (0xa927fec5)
    Type: messages.InactiveChats

    dates: Vector<int>
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0xa927fec5
    QUALNAME = 'messages.inactiveChats'
    _PARAMS = (
        ('dates', 'dates', 'Vector<int>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, dates: list, chats: list, users: list):
        self.dates = dates
        self.chats = chats
        self.users = users


@register
class VotesList(TLObject):
    """
    TL: messages.votesList  (0x0823f649)
    Type: messages.VotesList

    count: int
    votes: Vector<MessageUserVote>
    users: Vector<User>
    next_offset: flags.0?string
    """
    CONSTRUCTOR_ID = 0x0823f649
    QUALNAME = 'messages.votesList'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('count', 'count', 'int'),
        ('votes', 'votes', 'Vector<MessageUserVote>'),
        ('users', 'users', 'Vector<User>'),
        ('next_offset', 'next_offset', 'flags.0?string'),
    )

    def __init__(self, count: int, votes: list, users: list, next_offset: str = None):
        self.count = count
        self.votes = votes
        self.users = users
        self.next_offset = next_offset


@register
class MessageViews(TLObject):
    """
    TL: messages.messageViews  (0xb6c4f543)
    Type: messages.MessageViews

    views: Vector<MessageViews>
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0xb6c4f543
    QUALNAME = 'messages.messageViews'
    _PARAMS = (
        ('views', 'views', 'Vector<MessageViews>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, views: list, chats: list, users: list):
        self.views = views
        self.chats = chats
        self.users = users


@register
class DiscussionMessage(TLObject):
    """
    TL: messages.discussionMessage  (0xa6341782)
    Type: messages.DiscussionMessage

    messages: Vector<Message>
    max_id: flags.0?int
    read_inbox_max_id: flags.1?int
    read_outbox_max_id: flags.2?int
    unread_count: int
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0xa6341782
    QUALNAME = 'messages.discussionMessage'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('messages', 'messages', 'Vector<Message>'),
        ('max_id', 'max_id', 'flags.0?int'),
        ('read_inbox_max_id', 'read_inbox_max_id', 'flags.1?int'),
        ('read_outbox_max_id', 'read_outbox_max_id', 'flags.2?int'),
        ('unread_count', 'unread_count', 'int'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, messages: list, unread_count: int, chats: list, users: list, max_id: int = None, read_inbox_max_id: int = None, read_outbox_max_id: int = None):
        self.messages = messages
        self.max_id = max_id
        self.read_inbox_max_id = read_inbox_max_id
        self.read_outbox_max_id = read_outbox_max_id
        self.unread_count = unread_count
        self.chats = chats
        self.users = users


@register
class HistoryImport(TLObject):
    """
    TL: messages.historyImport  (0x1662af0b)
    Type: messages.HistoryImport

    id: long
    """
    CONSTRUCTOR_ID = 0x1662af0b
    QUALNAME = 'messages.historyImport'
    _PARAMS = (
        ('id', 'id', 'long'),
    )

    def __init__(self, id: int):
        self.id = id


@register
class HistoryImportParsed(TLObject):
    """
    TL: messages.historyImportParsed  (0x5e0fb7b9)
    Type: messages.HistoryImportParsed

    pm: flags.0?true
    group: flags.1?true
    title: flags.2?string
    """
    CONSTRUCTOR_ID = 0x5e0fb7b9
    QUALNAME = 'messages.historyImportParsed'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('pm', 'pm', 'flags.0?true'),
        ('group', 'group', 'flags.1?true'),
        ('title', 'title', 'flags.2?string'),
    )

    def __init__(self, pm: bool = None, group: bool = None, title: str = None):
        self.pm = pm
        self.group = group
        self.title = title


@register
class AffectedFoundMessages(TLObject):
    """
    TL: messages.affectedFoundMessages  (0xef8d3e6c)
    Type: messages.AffectedFoundMessages

    pts: int
    pts_count: int
    offset: int
    messages: Vector<int>
    """
    CONSTRUCTOR_ID = 0xef8d3e6c
    QUALNAME = 'messages.affectedFoundMessages'
    _PARAMS = (
        ('pts', 'pts', 'int'),
        ('pts_count', 'pts_count', 'int'),
        ('offset', 'offset', 'int'),
        ('messages', 'messages', 'Vector<int>'),
    )

    def __init__(self, pts: int, pts_count: int, offset: int, messages: list):
        self.pts = pts
        self.pts_count = pts_count
        self.offset = offset
        self.messages = messages


@register
class ExportedChatInvites(TLObject):
    """
    TL: messages.exportedChatInvites  (0xbdc62dcc)
    Type: messages.ExportedChatInvites

    count: int
    invites: Vector<ExportedChatInvite>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0xbdc62dcc
    QUALNAME = 'messages.exportedChatInvites'
    _PARAMS = (
        ('count', 'count', 'int'),
        ('invites', 'invites', 'Vector<ExportedChatInvite>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, count: int, invites: list, users: list):
        self.count = count
        self.invites = invites
        self.users = users


@register
class ExportedChatInvite(TLObject):
    """
    TL: messages.exportedChatInvite  (0x1871be50)
    Type: messages.ExportedChatInvite

    invite: ExportedChatInvite
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x1871be50
    QUALNAME = 'messages.exportedChatInvite'
    _PARAMS = (
        ('invite', 'invite', 'ExportedChatInvite'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, invite: 'TLObject', users: list):
        self.invite = invite
        self.users = users


@register
class ExportedChatInviteReplaced(TLObject):
    """
    TL: messages.exportedChatInviteReplaced  (0x222600ef)
    Type: messages.ExportedChatInvite

    invite: ExportedChatInvite
    new_invite: ExportedChatInvite
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x222600ef
    QUALNAME = 'messages.exportedChatInviteReplaced'
    _PARAMS = (
        ('invite', 'invite', 'ExportedChatInvite'),
        ('new_invite', 'new_invite', 'ExportedChatInvite'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, invite: 'TLObject', new_invite: 'TLObject', users: list):
        self.invite = invite
        self.new_invite = new_invite
        self.users = users


@register
class ChatInviteImporters(TLObject):
    """
    TL: messages.chatInviteImporters  (0x81b6b00a)
    Type: messages.ChatInviteImporters

    count: int
    importers: Vector<ChatInviteImporter>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x81b6b00a
    QUALNAME = 'messages.chatInviteImporters'
    _PARAMS = (
        ('count', 'count', 'int'),
        ('importers', 'importers', 'Vector<ChatInviteImporter>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, count: int, importers: list, users: list):
        self.count = count
        self.importers = importers
        self.users = users


@register
class ChatAdminsWithInvites(TLObject):
    """
    TL: messages.chatAdminsWithInvites  (0xb69b72d7)
    Type: messages.ChatAdminsWithInvites

    admins: Vector<ChatAdminWithInvites>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0xb69b72d7
    QUALNAME = 'messages.chatAdminsWithInvites'
    _PARAMS = (
        ('admins', 'admins', 'Vector<ChatAdminWithInvites>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, admins: list, users: list):
        self.admins = admins
        self.users = users


@register
class CheckedHistoryImportPeer(TLObject):
    """
    TL: messages.checkedHistoryImportPeer  (0xa24de717)
    Type: messages.CheckedHistoryImportPeer

    confirm_text: string
    """
    CONSTRUCTOR_ID = 0xa24de717
    QUALNAME = 'messages.checkedHistoryImportPeer'
    _PARAMS = (
        ('confirm_text', 'confirm_text', 'string'),
    )

    def __init__(self, confirm_text: str):
        self.confirm_text = confirm_text


@register
class SponsoredMessages(TLObject):
    """
    TL: messages.sponsoredMessages  (0x65a4c7d5)
    Type: messages.SponsoredMessages

    messages: Vector<SponsoredMessage>
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x65a4c7d5
    QUALNAME = 'messages.sponsoredMessages'
    _PARAMS = (
        ('messages', 'messages', 'Vector<SponsoredMessage>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, messages: list, chats: list, users: list):
        self.messages = messages
        self.chats = chats
        self.users = users


@register
class BotApp(TLObject):
    """
    TL: messages.botApp  (0xeb50adf5)
    Type: messages.BotApp

    inactive: flags.0?true
    request_write_access: flags.1?true
    has_settings: flags.2?true
    app: BotApp
    """
    CONSTRUCTOR_ID = 0xeb50adf5
    QUALNAME = 'messages.botApp'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('inactive', 'inactive', 'flags.0?true'),
        ('request_write_access', 'request_write_access', 'flags.1?true'),
        ('has_settings', 'has_settings', 'flags.2?true'),
        ('app', 'app', 'BotApp'),
    )

    def __init__(self, app: 'TLObject', inactive: bool = None, request_write_access: bool = None, has_settings: bool = None):
        self.inactive = inactive
        self.request_write_access = request_write_access
        self.has_settings = has_settings
        self.app = app
