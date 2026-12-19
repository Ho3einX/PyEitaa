"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, register


@register
class ContactsNotModified(TLObject):
    """
    TL: contacts.contactsNotModified  (0xb74ba9d2)
    Type: contacts.Contacts
    """
    CONSTRUCTOR_ID = 0xb74ba9d2
    QUALNAME = 'contacts.contactsNotModified'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class Contacts(TLObject):
    """
    TL: contacts.contacts  (0xeae87e42)
    Type: contacts.Contacts

    contacts: Vector<Contact>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0xeae87e42
    QUALNAME = 'contacts.contacts'
    _PARAMS = (
        ('contacts', 'contacts', 'Vector<Contact>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, contacts: list, users: list):
        self.contacts = contacts
        self.users = users


@register
class ImportedContacts(TLObject):
    """
    TL: contacts.importedContacts  (0x77d01c3b)
    Type: contacts.ImportedContacts

    imported: Vector<ImportedContact>
    popular_invites: Vector<PopularContact>
    retry_contacts: Vector<long>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x77d01c3b
    QUALNAME = 'contacts.importedContacts'
    _PARAMS = (
        ('imported', 'imported', 'Vector<ImportedContact>'),
        ('popular_invites', 'popular_invites', 'Vector<PopularContact>'),
        ('retry_contacts', 'retry_contacts', 'Vector<long>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, imported: list, popular_invites: list, retry_contacts: list, users: list):
        self.imported = imported
        self.popular_invites = popular_invites
        self.retry_contacts = retry_contacts
        self.users = users


@register
class Blocked(TLObject):
    """
    TL: contacts.blocked  (0x0ade1591)
    Type: contacts.Blocked

    blocked: Vector<PeerBlocked>
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x0ade1591
    QUALNAME = 'contacts.blocked'
    _PARAMS = (
        ('blocked', 'blocked', 'Vector<PeerBlocked>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, blocked: list, chats: list, users: list):
        self.blocked = blocked
        self.chats = chats
        self.users = users


@register
class BlockedSlice(TLObject):
    """
    TL: contacts.blockedSlice  (0xe1664194)
    Type: contacts.Blocked

    count: int
    blocked: Vector<PeerBlocked>
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0xe1664194
    QUALNAME = 'contacts.blockedSlice'
    _PARAMS = (
        ('count', 'count', 'int'),
        ('blocked', 'blocked', 'Vector<PeerBlocked>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, count: int, blocked: list, chats: list, users: list):
        self.count = count
        self.blocked = blocked
        self.chats = chats
        self.users = users


@register
class Found(TLObject):
    """
    TL: contacts.found  (0xb3134d9d)
    Type: contacts.Found

    my_results: Vector<Peer>
    results: Vector<Peer>
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0xb3134d9d
    QUALNAME = 'contacts.found'
    _PARAMS = (
        ('my_results', 'my_results', 'Vector<Peer>'),
        ('results', 'results', 'Vector<Peer>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, my_results: list, results: list, chats: list, users: list):
        self.my_results = my_results
        self.results = results
        self.chats = chats
        self.users = users


@register
class ResolvedPeer(TLObject):
    """
    TL: contacts.resolvedPeer  (0x7f077ad9)
    Type: contacts.ResolvedPeer

    peer: Peer
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x7f077ad9
    QUALNAME = 'contacts.resolvedPeer'
    _PARAMS = (
        ('peer', 'peer', 'Peer'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, peer: 'TLObject', chats: list, users: list):
        self.peer = peer
        self.chats = chats
        self.users = users


@register
class TopPeersNotModified(TLObject):
    """
    TL: contacts.topPeersNotModified  (0xde266ef5)
    Type: contacts.TopPeers
    """
    CONSTRUCTOR_ID = 0xde266ef5
    QUALNAME = 'contacts.topPeersNotModified'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class TopPeers(TLObject):
    """
    TL: contacts.topPeers  (0x70b772a8)
    Type: contacts.TopPeers

    categories: Vector<TopPeerCategoryPeers>
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x70b772a8
    QUALNAME = 'contacts.topPeers'
    _PARAMS = (
        ('categories', 'categories', 'Vector<TopPeerCategoryPeers>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, categories: list, chats: list, users: list):
        self.categories = categories
        self.chats = chats
        self.users = users


@register
class TopPeersDisabled(TLObject):
    """
    TL: contacts.topPeersDisabled  (0xb52c939d)
    Type: contacts.TopPeers
    """
    CONSTRUCTOR_ID = 0xb52c939d
    QUALNAME = 'contacts.topPeersDisabled'
    _PARAMS = (
    )

    def __init__(self):
        pass
