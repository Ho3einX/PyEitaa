"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, TLRequest, register
from ...helpers import generate_random_long


@register
class GetContactIDsRequest(TLRequest):
    """
    TL: contacts.getContactIDs  (0x7adc669d)
    Returns: Vector<int>

    hash: long
    """
    CONSTRUCTOR_ID = 0x7adc669d
    QUALNAME = 'contacts.getContactIDs'
    _PARAMS = (
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'Vector<int>'

    def __init__(self, hash: int):
        self.hash = hash


@register
class GetStatusesRequest(TLRequest):
    """
    TL: contacts.getStatuses  (0xc4a353ee)
    Returns: Vector<ContactStatus>
    """
    CONSTRUCTOR_ID = 0xc4a353ee
    QUALNAME = 'contacts.getStatuses'
    _PARAMS = (
    )
    _RESULT = 'Vector<ContactStatus>'

    def __init__(self):
        pass


@register
class GetContactsRequest(TLRequest):
    """
    TL: contacts.getContacts  (0x5dd69e12)
    Returns: contacts.Contacts

    hash: long
    """
    CONSTRUCTOR_ID = 0x5dd69e12
    QUALNAME = 'contacts.getContacts'
    _PARAMS = (
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'contacts.Contacts'

    def __init__(self, hash: int):
        self.hash = hash


@register
class ImportContactsRequest(TLRequest):
    """
    TL: contacts.importContacts  (0x2c800be5)
    Returns: contacts.ImportedContacts

    contacts: Vector<InputContact>
    replace: Bool
    """
    CONSTRUCTOR_ID = 0x2c800be5
    QUALNAME = 'contacts.importContacts'
    _PARAMS = (
        ('contacts', 'contacts', 'Vector<InputContact>'),
        ('replace', 'replace', 'Bool'),
    )
    _RESULT = 'contacts.ImportedContacts'

    def __init__(self, contacts: list, replace: bool):
        self.contacts = contacts
        self.replace = replace


@register
class DeleteContactsRequest(TLRequest):
    """
    TL: contacts.deleteContacts  (0x096a0e00)
    Returns: Updates

    id: Vector<InputUser>
    """
    CONSTRUCTOR_ID = 0x096a0e00
    QUALNAME = 'contacts.deleteContacts'
    _PARAMS = (
        ('id', 'id', 'Vector<InputUser>'),
    )
    _RESULT = 'Updates'

    def __init__(self, id: list):
        self.id = id


@register
class DeleteByPhonesRequest(TLRequest):
    """
    TL: contacts.deleteByPhones  (0x1013fd9e)
    Returns: Bool

    phones: Vector<string>
    """
    CONSTRUCTOR_ID = 0x1013fd9e
    QUALNAME = 'contacts.deleteByPhones'
    _PARAMS = (
        ('phones', 'phones', 'Vector<string>'),
    )
    _RESULT = 'Bool'

    def __init__(self, phones: list):
        self.phones = phones


@register
class BlockRequest(TLRequest):
    """
    TL: contacts.block  (0x68cc1411)
    Returns: Bool

    id: InputPeer
    """
    CONSTRUCTOR_ID = 0x68cc1411
    QUALNAME = 'contacts.block'
    _PARAMS = (
        ('id', 'id', 'InputPeer'),
    )
    _RESULT = 'Bool'

    def __init__(self, id: 'TLObject'):
        self.id = id


@register
class UnblockRequest(TLRequest):
    """
    TL: contacts.unblock  (0xbea65d50)
    Returns: Bool

    id: InputPeer
    """
    CONSTRUCTOR_ID = 0xbea65d50
    QUALNAME = 'contacts.unblock'
    _PARAMS = (
        ('id', 'id', 'InputPeer'),
    )
    _RESULT = 'Bool'

    def __init__(self, id: 'TLObject'):
        self.id = id


@register
class GetBlockedRequest(TLRequest):
    """
    TL: contacts.getBlocked  (0xf57c350f)
    Returns: contacts.Blocked

    offset: int
    limit: int
    """
    CONSTRUCTOR_ID = 0xf57c350f
    QUALNAME = 'contacts.getBlocked'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('limit', 'limit', 'int'),
    )
    _RESULT = 'contacts.Blocked'

    def __init__(self, offset: int, limit: int):
        self.offset = offset
        self.limit = limit


@register
class SearchRequest(TLRequest):
    """
    TL: contacts.search  (0x11f812d8)
    Returns: contacts.Found

    q: string
    limit: int
    """
    CONSTRUCTOR_ID = 0x11f812d8
    QUALNAME = 'contacts.search'
    _PARAMS = (
        ('q', 'q', 'string'),
        ('limit', 'limit', 'int'),
    )
    _RESULT = 'contacts.Found'

    def __init__(self, q: str, limit: int):
        self.q = q
        self.limit = limit


@register
class ResolveUsernameRequest(TLRequest):
    """
    TL: contacts.resolveUsername  (0xf93ccba3)
    Returns: contacts.ResolvedPeer

    username: string
    """
    CONSTRUCTOR_ID = 0xf93ccba3
    QUALNAME = 'contacts.resolveUsername'
    _PARAMS = (
        ('username', 'username', 'string'),
    )
    _RESULT = 'contacts.ResolvedPeer'

    def __init__(self, username: str):
        self.username = username


@register
class GetTopPeersRequest(TLRequest):
    """
    TL: contacts.getTopPeers  (0x973478b6)
    Returns: contacts.TopPeers

    correspondents: flags.0?true
    bots_pm: flags.1?true
    bots_inline: flags.2?true
    phone_calls: flags.3?true
    forward_users: flags.4?true
    forward_chats: flags.5?true
    groups: flags.10?true
    channels: flags.15?true
    offset: int
    limit: int
    hash: long
    """
    CONSTRUCTOR_ID = 0x973478b6
    QUALNAME = 'contacts.getTopPeers'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('correspondents', 'correspondents', 'flags.0?true'),
        ('bots_pm', 'bots_pm', 'flags.1?true'),
        ('bots_inline', 'bots_inline', 'flags.2?true'),
        ('phone_calls', 'phone_calls', 'flags.3?true'),
        ('forward_users', 'forward_users', 'flags.4?true'),
        ('forward_chats', 'forward_chats', 'flags.5?true'),
        ('groups', 'groups', 'flags.10?true'),
        ('channels', 'channels', 'flags.15?true'),
        ('offset', 'offset', 'int'),
        ('limit', 'limit', 'int'),
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'contacts.TopPeers'

    def __init__(self, offset: int, limit: int, hash: int, correspondents: bool = None, bots_pm: bool = None, bots_inline: bool = None, phone_calls: bool = None, forward_users: bool = None, forward_chats: bool = None, groups: bool = None, channels: bool = None):
        self.correspondents = correspondents
        self.bots_pm = bots_pm
        self.bots_inline = bots_inline
        self.phone_calls = phone_calls
        self.forward_users = forward_users
        self.forward_chats = forward_chats
        self.groups = groups
        self.channels = channels
        self.offset = offset
        self.limit = limit
        self.hash = hash


@register
class ResetTopPeerRatingRequest(TLRequest):
    """
    TL: contacts.resetTopPeerRating  (0x1ae373ac)
    Returns: Bool

    category: TopPeerCategory
    peer: InputPeer
    """
    CONSTRUCTOR_ID = 0x1ae373ac
    QUALNAME = 'contacts.resetTopPeerRating'
    _PARAMS = (
        ('category', 'category', 'TopPeerCategory'),
        ('peer', 'peer', 'InputPeer'),
    )
    _RESULT = 'Bool'

    def __init__(self, category: 'TLObject', peer: 'TLObject'):
        self.category = category
        self.peer = peer


@register
class ResetSavedRequest(TLRequest):
    """
    TL: contacts.resetSaved  (0x879537f1)
    Returns: Bool
    """
    CONSTRUCTOR_ID = 0x879537f1
    QUALNAME = 'contacts.resetSaved'
    _PARAMS = (
    )
    _RESULT = 'Bool'

    def __init__(self):
        pass


@register
class GetSavedRequest(TLRequest):
    """
    TL: contacts.getSaved  (0x82f1e39f)
    Returns: Vector<SavedContact>
    """
    CONSTRUCTOR_ID = 0x82f1e39f
    QUALNAME = 'contacts.getSaved'
    _PARAMS = (
    )
    _RESULT = 'Vector<SavedContact>'

    def __init__(self):
        pass


@register
class ToggleTopPeersRequest(TLRequest):
    """
    TL: contacts.toggleTopPeers  (0x8514bdda)
    Returns: Bool

    enabled: Bool
    """
    CONSTRUCTOR_ID = 0x8514bdda
    QUALNAME = 'contacts.toggleTopPeers'
    _PARAMS = (
        ('enabled', 'enabled', 'Bool'),
    )
    _RESULT = 'Bool'

    def __init__(self, enabled: bool):
        self.enabled = enabled


@register
class AddContactRequest(TLRequest):
    """
    TL: contacts.addContact  (0xe8f463d0)
    Returns: Updates

    add_phone_privacy_exception: flags.0?true
    id: InputUser
    first_name: string
    last_name: string
    phone: string
    """
    CONSTRUCTOR_ID = 0xe8f463d0
    QUALNAME = 'contacts.addContact'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('add_phone_privacy_exception', 'add_phone_privacy_exception', 'flags.0?true'),
        ('id', 'id', 'InputUser'),
        ('first_name', 'first_name', 'string'),
        ('last_name', 'last_name', 'string'),
        ('phone', 'phone', 'string'),
    )
    _RESULT = 'Updates'

    def __init__(self, id: 'TLObject', first_name: str, last_name: str, phone: str, add_phone_privacy_exception: bool = None):
        self.add_phone_privacy_exception = add_phone_privacy_exception
        self.id = id
        self.first_name = first_name
        self.last_name = last_name
        self.phone = phone


@register
class AcceptContactRequest(TLRequest):
    """
    TL: contacts.acceptContact  (0xf831a20f)
    Returns: Updates

    id: InputUser
    """
    CONSTRUCTOR_ID = 0xf831a20f
    QUALNAME = 'contacts.acceptContact'
    _PARAMS = (
        ('id', 'id', 'InputUser'),
    )
    _RESULT = 'Updates'

    def __init__(self, id: 'TLObject'):
        self.id = id


@register
class GetLocatedRequest(TLRequest):
    """
    TL: contacts.getLocated  (0xd348bc44)
    Returns: Updates

    background: flags.1?true
    geo_point: InputGeoPoint
    self_expires: flags.0?int
    """
    CONSTRUCTOR_ID = 0xd348bc44
    QUALNAME = 'contacts.getLocated'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('background', 'background', 'flags.1?true'),
        ('geo_point', 'geo_point', 'InputGeoPoint'),
        ('self_expires', 'self_expires', 'flags.0?int'),
    )
    _RESULT = 'Updates'

    def __init__(self, geo_point: 'TLObject', background: bool = None, self_expires: int = None):
        self.background = background
        self.geo_point = geo_point
        self.self_expires = self_expires


@register
class BlockFromRepliesRequest(TLRequest):
    """
    TL: contacts.blockFromReplies  (0x29a8962c)
    Returns: Updates

    delete_message: flags.0?true
    delete_history: flags.1?true
    report_spam: flags.2?true
    msg_id: int
    """
    CONSTRUCTOR_ID = 0x29a8962c
    QUALNAME = 'contacts.blockFromReplies'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('delete_message', 'delete_message', 'flags.0?true'),
        ('delete_history', 'delete_history', 'flags.1?true'),
        ('report_spam', 'report_spam', 'flags.2?true'),
        ('msg_id', 'msg_id', 'int'),
    )
    _RESULT = 'Updates'

    def __init__(self, msg_id: int, delete_message: bool = None, delete_history: bool = None, report_spam: bool = None):
        self.delete_message = delete_message
        self.delete_history = delete_history
        self.report_spam = report_spam
        self.msg_id = msg_id
