"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, TLRequest, register
from ...helpers import generate_random_long


@register
class GetConfigRequest(TLRequest):
    """
    TL: help.getConfig  (0xc4f9186b)
    Returns: Config
    """
    CONSTRUCTOR_ID = 0xc4f9186b
    QUALNAME = 'help.getConfig'
    _PARAMS = (
    )
    _RESULT = 'Config'

    def __init__(self):
        pass


@register
class GetNearestDcRequest(TLRequest):
    """
    TL: help.getNearestDc  (0x1fb33026)
    Returns: NearestDc
    """
    CONSTRUCTOR_ID = 0x1fb33026
    QUALNAME = 'help.getNearestDc'
    _PARAMS = (
    )
    _RESULT = 'NearestDc'

    def __init__(self):
        pass


@register
class GetAppUpdateRequest(TLRequest):
    """
    TL: help.getAppUpdate  (0x522d5a7d)
    Returns: help.AppUpdate

    source: string
    """
    CONSTRUCTOR_ID = 0x522d5a7d
    QUALNAME = 'help.getAppUpdate'
    _PARAMS = (
        ('source', 'source', 'string'),
    )
    _RESULT = 'help.AppUpdate'

    def __init__(self, source: str):
        self.source = source


@register
class GetInviteTextRequest(TLRequest):
    """
    TL: help.getInviteText  (0x4d392343)
    Returns: help.InviteText
    """
    CONSTRUCTOR_ID = 0x4d392343
    QUALNAME = 'help.getInviteText'
    _PARAMS = (
    )
    _RESULT = 'help.InviteText'

    def __init__(self):
        pass


@register
class GetSupportRequest(TLRequest):
    """
    TL: help.getSupport  (0x9cdf08cd)
    Returns: help.Support
    """
    CONSTRUCTOR_ID = 0x9cdf08cd
    QUALNAME = 'help.getSupport'
    _PARAMS = (
    )
    _RESULT = 'help.Support'

    def __init__(self):
        pass


@register
class GetAppChangelogRequest(TLRequest):
    """
    TL: help.getAppChangelog  (0x9010ef6f)
    Returns: Updates

    prev_app_version: string
    """
    CONSTRUCTOR_ID = 0x9010ef6f
    QUALNAME = 'help.getAppChangelog'
    _PARAMS = (
        ('prev_app_version', 'prev_app_version', 'string'),
    )
    _RESULT = 'Updates'

    def __init__(self, prev_app_version: str):
        self.prev_app_version = prev_app_version


@register
class SetBotUpdatesStatusRequest(TLRequest):
    """
    TL: help.setBotUpdatesStatus  (0xec22cfcd)
    Returns: Bool

    pending_updates_count: int
    message: string
    """
    CONSTRUCTOR_ID = 0xec22cfcd
    QUALNAME = 'help.setBotUpdatesStatus'
    _PARAMS = (
        ('pending_updates_count', 'pending_updates_count', 'int'),
        ('message', 'message', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, pending_updates_count: int, message: str):
        self.pending_updates_count = pending_updates_count
        self.message = message


@register
class GetCdnConfigRequest(TLRequest):
    """
    TL: help.getCdnConfig  (0x52029342)
    Returns: CdnConfig
    """
    CONSTRUCTOR_ID = 0x52029342
    QUALNAME = 'help.getCdnConfig'
    _PARAMS = (
    )
    _RESULT = 'CdnConfig'

    def __init__(self):
        pass


@register
class GetRecentMeUrlsRequest(TLRequest):
    """
    TL: help.getRecentMeUrls  (0x3dc0f114)
    Returns: help.RecentMeUrls

    referer: string
    """
    CONSTRUCTOR_ID = 0x3dc0f114
    QUALNAME = 'help.getRecentMeUrls'
    _PARAMS = (
        ('referer', 'referer', 'string'),
    )
    _RESULT = 'help.RecentMeUrls'

    def __init__(self, referer: str):
        self.referer = referer


@register
class GetTermsOfServiceUpdateRequest(TLRequest):
    """
    TL: help.getTermsOfServiceUpdate  (0x2ca51fd1)
    Returns: help.TermsOfServiceUpdate
    """
    CONSTRUCTOR_ID = 0x2ca51fd1
    QUALNAME = 'help.getTermsOfServiceUpdate'
    _PARAMS = (
    )
    _RESULT = 'help.TermsOfServiceUpdate'

    def __init__(self):
        pass


@register
class AcceptTermsOfServiceRequest(TLRequest):
    """
    TL: help.acceptTermsOfService  (0xee72f79a)
    Returns: Bool

    id: DataJSON
    """
    CONSTRUCTOR_ID = 0xee72f79a
    QUALNAME = 'help.acceptTermsOfService'
    _PARAMS = (
        ('id', 'id', 'DataJSON'),
    )
    _RESULT = 'Bool'

    def __init__(self, id: 'TLObject'):
        self.id = id


@register
class GetDeepLinkInfoRequest(TLRequest):
    """
    TL: help.getDeepLinkInfo  (0x3fedc75f)
    Returns: help.DeepLinkInfo

    path: string
    """
    CONSTRUCTOR_ID = 0x3fedc75f
    QUALNAME = 'help.getDeepLinkInfo'
    _PARAMS = (
        ('path', 'path', 'string'),
    )
    _RESULT = 'help.DeepLinkInfo'

    def __init__(self, path: str):
        self.path = path


@register
class GetAppConfigRequest(TLRequest):
    """
    TL: help.getAppConfig  (0x98914110)
    Returns: JSONValue
    """
    CONSTRUCTOR_ID = 0x98914110
    QUALNAME = 'help.getAppConfig'
    _PARAMS = (
    )
    _RESULT = 'JSONValue'

    def __init__(self):
        pass


@register
class SaveAppLogRequest(TLRequest):
    """
    TL: help.saveAppLog  (0x6f02f748)
    Returns: Bool

    events: Vector<InputAppEvent>
    """
    CONSTRUCTOR_ID = 0x6f02f748
    QUALNAME = 'help.saveAppLog'
    _PARAMS = (
        ('events', 'events', 'Vector<InputAppEvent>'),
    )
    _RESULT = 'Bool'

    def __init__(self, events: list):
        self.events = events


@register
class GetPassportConfigRequest(TLRequest):
    """
    TL: help.getPassportConfig  (0xc661ad08)
    Returns: help.PassportConfig

    hash: int
    """
    CONSTRUCTOR_ID = 0xc661ad08
    QUALNAME = 'help.getPassportConfig'
    _PARAMS = (
        ('hash', 'hash', 'int'),
    )
    _RESULT = 'help.PassportConfig'

    def __init__(self, hash: int):
        self.hash = hash


@register
class GetSupportNameRequest(TLRequest):
    """
    TL: help.getSupportName  (0xd360e72c)
    Returns: help.SupportName
    """
    CONSTRUCTOR_ID = 0xd360e72c
    QUALNAME = 'help.getSupportName'
    _PARAMS = (
    )
    _RESULT = 'help.SupportName'

    def __init__(self):
        pass


@register
class GetUserInfoRequest(TLRequest):
    """
    TL: help.getUserInfo  (0x038a08d3)
    Returns: help.UserInfo

    user_id: InputUser
    """
    CONSTRUCTOR_ID = 0x038a08d3
    QUALNAME = 'help.getUserInfo'
    _PARAMS = (
        ('user_id', 'user_id', 'InputUser'),
    )
    _RESULT = 'help.UserInfo'

    def __init__(self, user_id: 'TLObject'):
        self.user_id = user_id


@register
class EditUserInfoRequest(TLRequest):
    """
    TL: help.editUserInfo  (0x66b91b70)
    Returns: help.UserInfo

    user_id: InputUser
    message: string
    entities: Vector<MessageEntity>
    """
    CONSTRUCTOR_ID = 0x66b91b70
    QUALNAME = 'help.editUserInfo'
    _PARAMS = (
        ('user_id', 'user_id', 'InputUser'),
        ('message', 'message', 'string'),
        ('entities', 'entities', 'Vector<MessageEntity>'),
    )
    _RESULT = 'help.UserInfo'

    def __init__(self, user_id: 'TLObject', message: str, entities: list):
        self.user_id = user_id
        self.message = message
        self.entities = entities


@register
class GetPromoDataRequest(TLRequest):
    """
    TL: help.getPromoData  (0xc0977421)
    Returns: help.PromoData
    """
    CONSTRUCTOR_ID = 0xc0977421
    QUALNAME = 'help.getPromoData'
    _PARAMS = (
    )
    _RESULT = 'help.PromoData'

    def __init__(self):
        pass


@register
class HidePromoDataRequest(TLRequest):
    """
    TL: help.hidePromoData  (0x1e251c95)
    Returns: Bool

    peer: InputPeer
    """
    CONSTRUCTOR_ID = 0x1e251c95
    QUALNAME = 'help.hidePromoData'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject'):
        self.peer = peer


@register
class DismissSuggestionRequest(TLRequest):
    """
    TL: help.dismissSuggestion  (0xf50dbaa1)
    Returns: Bool

    peer: InputPeer
    suggestion: string
    """
    CONSTRUCTOR_ID = 0xf50dbaa1
    QUALNAME = 'help.dismissSuggestion'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('suggestion', 'suggestion', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject', suggestion: str):
        self.peer = peer
        self.suggestion = suggestion


@register
class GetCountriesListRequest(TLRequest):
    """
    TL: help.getCountriesList  (0x735787a8)
    Returns: help.CountriesList

    lang_code: string
    hash: int
    """
    CONSTRUCTOR_ID = 0x735787a8
    QUALNAME = 'help.getCountriesList'
    _PARAMS = (
        ('lang_code', 'lang_code', 'string'),
        ('hash', 'hash', 'int'),
    )
    _RESULT = 'help.CountriesList'

    def __init__(self, lang_code: str, hash: int):
        self.lang_code = lang_code
        self.hash = hash
