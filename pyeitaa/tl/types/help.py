"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, register


@register
class AppUpdate(TLObject):
    """
    TL: help.appUpdate  (0xccbbce30)
    Type: help.AppUpdate

    can_not_skip: flags.0?true
    id: int
    version: string
    text: string
    entities: Vector<MessageEntity>
    document: flags.1?Document
    url: flags.2?string
    sticker: flags.3?Document
    """
    CONSTRUCTOR_ID = 0xccbbce30
    QUALNAME = 'help.appUpdate'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('can_not_skip', 'can_not_skip', 'flags.0?true'),
        ('id', 'id', 'int'),
        ('version', 'version', 'string'),
        ('text', 'text', 'string'),
        ('entities', 'entities', 'Vector<MessageEntity>'),
        ('document', 'document', 'flags.1?Document'),
        ('url', 'url', 'flags.2?string'),
        ('sticker', 'sticker', 'flags.3?Document'),
    )

    def __init__(self, id: int, version: str, text: str, entities: list, can_not_skip: bool = None, document: 'TLObject' = None, url: str = None, sticker: 'TLObject' = None):
        self.can_not_skip = can_not_skip
        self.id = id
        self.version = version
        self.text = text
        self.entities = entities
        self.document = document
        self.url = url
        self.sticker = sticker


@register
class NoAppUpdate(TLObject):
    """
    TL: help.noAppUpdate  (0xc45a6536)
    Type: help.AppUpdate
    """
    CONSTRUCTOR_ID = 0xc45a6536
    QUALNAME = 'help.noAppUpdate'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InviteText(TLObject):
    """
    TL: help.inviteText  (0x18cb9f78)
    Type: help.InviteText

    message: string
    """
    CONSTRUCTOR_ID = 0x18cb9f78
    QUALNAME = 'help.inviteText'
    _PARAMS = (
        ('message', 'message', 'string'),
    )

    def __init__(self, message: str):
        self.message = message


@register
class Support(TLObject):
    """
    TL: help.support  (0x17c6b5f6)
    Type: help.Support

    phone_number: string
    user: User
    """
    CONSTRUCTOR_ID = 0x17c6b5f6
    QUALNAME = 'help.support'
    _PARAMS = (
        ('phone_number', 'phone_number', 'string'),
        ('user', 'user', 'User'),
    )

    def __init__(self, phone_number: str, user: 'TLObject'):
        self.phone_number = phone_number
        self.user = user


@register
class TermsOfService(TLObject):
    """
    TL: help.termsOfService  (0x780a0310)
    Type: help.TermsOfService

    popup: flags.0?true
    id: DataJSON
    text: string
    entities: Vector<MessageEntity>
    min_age_confirm: flags.1?int
    """
    CONSTRUCTOR_ID = 0x780a0310
    QUALNAME = 'help.termsOfService'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('popup', 'popup', 'flags.0?true'),
        ('id', 'id', 'DataJSON'),
        ('text', 'text', 'string'),
        ('entities', 'entities', 'Vector<MessageEntity>'),
        ('min_age_confirm', 'min_age_confirm', 'flags.1?int'),
    )

    def __init__(self, id: 'TLObject', text: str, entities: list, popup: bool = None, min_age_confirm: int = None):
        self.popup = popup
        self.id = id
        self.text = text
        self.entities = entities
        self.min_age_confirm = min_age_confirm


@register
class RecentMeUrls(TLObject):
    """
    TL: help.recentMeUrls  (0x0e0310d7)
    Type: help.RecentMeUrls

    urls: Vector<RecentMeUrl>
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x0e0310d7
    QUALNAME = 'help.recentMeUrls'
    _PARAMS = (
        ('urls', 'urls', 'Vector<RecentMeUrl>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, urls: list, chats: list, users: list):
        self.urls = urls
        self.chats = chats
        self.users = users


@register
class TermsOfServiceUpdateEmpty(TLObject):
    """
    TL: help.termsOfServiceUpdateEmpty  (0xe3309f7f)
    Type: help.TermsOfServiceUpdate

    expires: int
    """
    CONSTRUCTOR_ID = 0xe3309f7f
    QUALNAME = 'help.termsOfServiceUpdateEmpty'
    _PARAMS = (
        ('expires', 'expires', 'int'),
    )

    def __init__(self, expires: int):
        self.expires = expires


@register
class TermsOfServiceUpdate(TLObject):
    """
    TL: help.termsOfServiceUpdate  (0x28ecf961)
    Type: help.TermsOfServiceUpdate

    expires: int
    terms_of_service: help.TermsOfService
    """
    CONSTRUCTOR_ID = 0x28ecf961
    QUALNAME = 'help.termsOfServiceUpdate'
    _PARAMS = (
        ('expires', 'expires', 'int'),
        ('terms_of_service', 'terms_of_service', 'help.TermsOfService'),
    )

    def __init__(self, expires: int, terms_of_service: 'TLObject'):
        self.expires = expires
        self.terms_of_service = terms_of_service


@register
class DeepLinkInfoEmpty(TLObject):
    """
    TL: help.deepLinkInfoEmpty  (0x66afa166)
    Type: help.DeepLinkInfo
    """
    CONSTRUCTOR_ID = 0x66afa166
    QUALNAME = 'help.deepLinkInfoEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class DeepLinkInfo(TLObject):
    """
    TL: help.deepLinkInfo  (0x6a4ee832)
    Type: help.DeepLinkInfo

    update_app: flags.0?true
    message: string
    entities: flags.1?Vector<MessageEntity>
    """
    CONSTRUCTOR_ID = 0x6a4ee832
    QUALNAME = 'help.deepLinkInfo'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('update_app', 'update_app', 'flags.0?true'),
        ('message', 'message', 'string'),
        ('entities', 'entities', 'flags.1?Vector<MessageEntity>'),
    )

    def __init__(self, message: str, update_app: bool = None, entities: list = None):
        self.update_app = update_app
        self.message = message
        self.entities = entities


@register
class PassportConfigNotModified(TLObject):
    """
    TL: help.passportConfigNotModified  (0xbfb9f457)
    Type: help.PassportConfig
    """
    CONSTRUCTOR_ID = 0xbfb9f457
    QUALNAME = 'help.passportConfigNotModified'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class PassportConfig(TLObject):
    """
    TL: help.passportConfig  (0xa098d6af)
    Type: help.PassportConfig

    hash: int
    countries_langs: DataJSON
    """
    CONSTRUCTOR_ID = 0xa098d6af
    QUALNAME = 'help.passportConfig'
    _PARAMS = (
        ('hash', 'hash', 'int'),
        ('countries_langs', 'countries_langs', 'DataJSON'),
    )

    def __init__(self, hash: int, countries_langs: 'TLObject'):
        self.hash = hash
        self.countries_langs = countries_langs


@register
class SupportName(TLObject):
    """
    TL: help.supportName  (0x8c05f1c9)
    Type: help.SupportName

    name: string
    """
    CONSTRUCTOR_ID = 0x8c05f1c9
    QUALNAME = 'help.supportName'
    _PARAMS = (
        ('name', 'name', 'string'),
    )

    def __init__(self, name: str):
        self.name = name


@register
class UserInfoEmpty(TLObject):
    """
    TL: help.userInfoEmpty  (0xf3ae2eed)
    Type: help.UserInfo
    """
    CONSTRUCTOR_ID = 0xf3ae2eed
    QUALNAME = 'help.userInfoEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class UserInfo(TLObject):
    """
    TL: help.userInfo  (0x01eb3758)
    Type: help.UserInfo

    message: string
    entities: Vector<MessageEntity>
    author: string
    date: int
    """
    CONSTRUCTOR_ID = 0x01eb3758
    QUALNAME = 'help.userInfo'
    _PARAMS = (
        ('message', 'message', 'string'),
        ('entities', 'entities', 'Vector<MessageEntity>'),
        ('author', 'author', 'string'),
        ('date', 'date', 'int'),
    )

    def __init__(self, message: str, entities: list, author: str, date: int):
        self.message = message
        self.entities = entities
        self.author = author
        self.date = date


@register
class PromoDataEmpty(TLObject):
    """
    TL: help.promoDataEmpty  (0x98f6ac75)
    Type: help.PromoData

    expires: int
    """
    CONSTRUCTOR_ID = 0x98f6ac75
    QUALNAME = 'help.promoDataEmpty'
    _PARAMS = (
        ('expires', 'expires', 'int'),
    )

    def __init__(self, expires: int):
        self.expires = expires


@register
class PromoData(TLObject):
    """
    TL: help.promoData  (0x8c39793f)
    Type: help.PromoData

    proxy: flags.0?true
    expires: int
    peer: Peer
    chats: Vector<Chat>
    users: Vector<User>
    psa_type: flags.1?string
    psa_message: flags.2?string
    """
    CONSTRUCTOR_ID = 0x8c39793f
    QUALNAME = 'help.promoData'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('proxy', 'proxy', 'flags.0?true'),
        ('expires', 'expires', 'int'),
        ('peer', 'peer', 'Peer'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
        ('psa_type', 'psa_type', 'flags.1?string'),
        ('psa_message', 'psa_message', 'flags.2?string'),
    )

    def __init__(self, expires: int, peer: 'TLObject', chats: list, users: list, proxy: bool = None, psa_type: str = None, psa_message: str = None):
        self.proxy = proxy
        self.expires = expires
        self.peer = peer
        self.chats = chats
        self.users = users
        self.psa_type = psa_type
        self.psa_message = psa_message


@register
class CountryCode(TLObject):
    """
    TL: help.countryCode  (0x4203c5ef)
    Type: help.CountryCode

    country_code: string
    prefixes: flags.0?Vector<string>
    patterns: flags.1?Vector<string>
    """
    CONSTRUCTOR_ID = 0x4203c5ef
    QUALNAME = 'help.countryCode'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('country_code', 'country_code', 'string'),
        ('prefixes', 'prefixes', 'flags.0?Vector<string>'),
        ('patterns', 'patterns', 'flags.1?Vector<string>'),
    )

    def __init__(self, country_code: str, prefixes: list = None, patterns: list = None):
        self.country_code = country_code
        self.prefixes = prefixes
        self.patterns = patterns


@register
class Country(TLObject):
    """
    TL: help.country  (0xc3878e23)
    Type: help.Country

    hidden: flags.0?true
    iso2: string
    default_name: string
    name: flags.1?string
    country_codes: Vector<help.CountryCode>
    """
    CONSTRUCTOR_ID = 0xc3878e23
    QUALNAME = 'help.country'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('hidden', 'hidden', 'flags.0?true'),
        ('iso2', 'iso2', 'string'),
        ('default_name', 'default_name', 'string'),
        ('name', 'name', 'flags.1?string'),
        ('country_codes', 'country_codes', 'Vector<help.CountryCode>'),
    )

    def __init__(self, iso2: str, default_name: str, country_codes: list, hidden: bool = None, name: str = None):
        self.hidden = hidden
        self.iso2 = iso2
        self.default_name = default_name
        self.name = name
        self.country_codes = country_codes


@register
class CountriesListNotModified(TLObject):
    """
    TL: help.countriesListNotModified  (0x93cc1f32)
    Type: help.CountriesList
    """
    CONSTRUCTOR_ID = 0x93cc1f32
    QUALNAME = 'help.countriesListNotModified'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class CountriesList(TLObject):
    """
    TL: help.countriesList  (0x87d0759e)
    Type: help.CountriesList

    countries: Vector<help.Country>
    hash: int
    """
    CONSTRUCTOR_ID = 0x87d0759e
    QUALNAME = 'help.countriesList'
    _PARAMS = (
        ('countries', 'countries', 'Vector<help.Country>'),
        ('hash', 'hash', 'int'),
    )

    def __init__(self, countries: list, hash: int):
        self.countries = countries
        self.hash = hash
