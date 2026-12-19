"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, TLRequest, register
from ...helpers import generate_random_long


@register
class InvokeAfterMsgRequest(TLRequest):
    """
    TL: invokeAfterMsg  (0xcb9f372d)
    Returns: X

    msg_id: long
    query: !X
    """
    CONSTRUCTOR_ID = 0xcb9f372d
    QUALNAME = 'invokeAfterMsg'
    _PARAMS = (
        ('msg_id', 'msg_id', 'long'),
        ('query', 'query', '!X'),
    )
    _RESULT = 'X'

    def __init__(self, msg_id: int, query: 'TLObject'):
        self.msg_id = msg_id
        self.query = query


@register
class InvokeAfterMsgsRequest(TLRequest):
    """
    TL: invokeAfterMsgs  (0x3dc4b4f0)
    Returns: X

    msg_ids: Vector<long>
    query: !X
    """
    CONSTRUCTOR_ID = 0x3dc4b4f0
    QUALNAME = 'invokeAfterMsgs'
    _PARAMS = (
        ('msg_ids', 'msg_ids', 'Vector<long>'),
        ('query', 'query', '!X'),
    )
    _RESULT = 'X'

    def __init__(self, msg_ids: list, query: 'TLObject'):
        self.msg_ids = msg_ids
        self.query = query


@register
class InitConnectionRequest(TLRequest):
    """
    TL: initConnection  (0xc1cd5ea9)
    Returns: X

    api_id: int
    device_model: string
    system_version: string
    app_version: string
    system_lang_code: string
    lang_pack: string
    lang_code: string
    proxy: flags.0?InputClientProxy
    params: flags.1?JSONValue
    query: !X
    """
    CONSTRUCTOR_ID = 0xc1cd5ea9
    QUALNAME = 'initConnection'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('api_id', 'api_id', 'int'),
        ('device_model', 'device_model', 'string'),
        ('system_version', 'system_version', 'string'),
        ('app_version', 'app_version', 'string'),
        ('system_lang_code', 'system_lang_code', 'string'),
        ('lang_pack', 'lang_pack', 'string'),
        ('lang_code', 'lang_code', 'string'),
        ('proxy', 'proxy', 'flags.0?InputClientProxy'),
        ('params', 'params', 'flags.1?JSONValue'),
        ('query', 'query', '!X'),
    )
    _RESULT = 'X'

    def __init__(self, api_id: int, device_model: str, system_version: str, app_version: str, system_lang_code: str, lang_pack: str, lang_code: str, query: 'TLObject', proxy: 'TLObject' = None, params: 'TLObject' = None):
        self.api_id = api_id
        self.device_model = device_model
        self.system_version = system_version
        self.app_version = app_version
        self.system_lang_code = system_lang_code
        self.lang_pack = lang_pack
        self.lang_code = lang_code
        self.proxy = proxy
        self.params = params
        self.query = query


@register
class InvokeWithLayerRequest(TLRequest):
    """
    TL: invokeWithLayer  (0xda9b0d0d)
    Returns: X

    layer: int
    query: !X
    """
    CONSTRUCTOR_ID = 0xda9b0d0d
    QUALNAME = 'invokeWithLayer'
    _PARAMS = (
        ('layer', 'layer', 'int'),
        ('query', 'query', '!X'),
    )
    _RESULT = 'X'

    def __init__(self, layer: int, query: 'TLObject'):
        self.layer = layer
        self.query = query


@register
class InvokeWithoutUpdatesRequest(TLRequest):
    """
    TL: invokeWithoutUpdates  (0xbf9459b7)
    Returns: X

    query: !X
    """
    CONSTRUCTOR_ID = 0xbf9459b7
    QUALNAME = 'invokeWithoutUpdates'
    _PARAMS = (
        ('query', 'query', '!X'),
    )
    _RESULT = 'X'

    def __init__(self, query: 'TLObject'):
        self.query = query


@register
class InvokeWithMessagesRangeRequest(TLRequest):
    """
    TL: invokeWithMessagesRange  (0x365275f2)
    Returns: X

    range: MessageRange
    query: !X
    """
    CONSTRUCTOR_ID = 0x365275f2
    QUALNAME = 'invokeWithMessagesRange'
    _PARAMS = (
        ('range', 'range', 'MessageRange'),
        ('query', 'query', '!X'),
    )
    _RESULT = 'X'

    def __init__(self, range: 'TLObject', query: 'TLObject'):
        self.range = range
        self.query = query


@register
class InvokeWithTakeoutRequest(TLRequest):
    """
    TL: invokeWithTakeout  (0xaca9fd2e)
    Returns: X

    takeout_id: long
    query: !X
    """
    CONSTRUCTOR_ID = 0xaca9fd2e
    QUALNAME = 'invokeWithTakeout'
    _PARAMS = (
        ('takeout_id', 'takeout_id', 'long'),
        ('query', 'query', '!X'),
    )
    _RESULT = 'X'

    def __init__(self, takeout_id: int, query: 'TLObject'):
        self.takeout_id = takeout_id
        self.query = query


@register
class EitaaObjectRequest(TLRequest):
    """
    TL: eitaaObject  (0x7abe77ed)
    Returns: EitaaObject

    token: string
    imei: string
    packed_data: bytes
    layer: int
    flags: int
    """
    CONSTRUCTOR_ID = 0x7abe77ed
    QUALNAME = 'eitaaObject'
    _PARAMS = (
        ('token', 'token', 'string'),
        ('imei', 'imei', 'string'),
        ('packed_data', 'packed_data', 'bytes'),
        ('layer', 'layer', 'int'),
        ('flags', 'flags', 'int'),
    )
    _RESULT = 'EitaaObject'

    def __init__(self, token: str, imei: str, packed_data: bytes, layer: int, flags: int):
        self.token = token
        self.imei = imei
        self.packed_data = packed_data
        self.layer = layer
        self.flags = flags


@register
class EitaaIosObjectRequest(TLRequest):
    """
    TL: eitaaIosObject  (0x71c2d22c)
    Returns: EitaaIosObject

    token: string
    imei: string
    packed_data: bytes
    layer: int
    build_version: int
    """
    CONSTRUCTOR_ID = 0x71c2d22c
    QUALNAME = 'eitaaIosObject'
    _PARAMS = (
        ('token', 'token', 'string'),
        ('imei', 'imei', 'string'),
        ('flags', 'flags', FLAGS_MARK),
        ('packed_data', 'packed_data', 'bytes'),
        ('layer', 'layer', 'int'),
        ('build_version', 'build_version', 'int'),
    )
    _RESULT = 'EitaaIosObject'

    def __init__(self, token: str, imei: str, packed_data: bytes, layer: int, build_version: int):
        self.token = token
        self.imei = imei
        self.packed_data = packed_data
        self.layer = layer
        self.build_version = build_version


@register
class EitaaRefreshTokenRequest(TLRequest):
    """
    TL: eitaaRefreshToken  (0xdc452369)
    Returns: EitaaRefreshToken

    app_info: EitaaAppInfo
    """
    CONSTRUCTOR_ID = 0xdc452369
    QUALNAME = 'eitaaRefreshToken'
    _PARAMS = (
        ('app_info', 'app_info', 'EitaaAppInfo'),
    )
    _RESULT = 'EitaaRefreshToken'

    def __init__(self, app_info: 'TLObject'):
        self.app_info = app_info


@register
class GetAuthHashRequest(TLRequest):
    """
    TL: getAuthHash  (0xd16eddd3)
    Returns: UserPayHash

    location: InputAuthHash
    app_info: flags.0?EitaaAppInfo
    """
    CONSTRUCTOR_ID = 0xd16eddd3
    QUALNAME = 'getAuthHash'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('location', 'location', 'InputAuthHash'),
        ('app_info', 'app_info', 'flags.0?EitaaAppInfo'),
    )
    _RESULT = 'UserPayHash'

    def __init__(self, location: 'TLObject', app_info: 'TLObject' = None):
        self.location = location
        self.app_info = app_info


@register
class LiveGetMediaRequest(TLRequest):
    """
    TL: liveGetMedia  (0x4731a7ba)
    Returns: LiveGetMedia

    id: long
    access_hash: long
    """
    CONSTRUCTOR_ID = 0x4731a7ba
    QUALNAME = 'liveGetMedia'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
    )
    _RESULT = 'LiveGetMedia'

    def __init__(self, id: int, access_hash: int):
        self.id = id
        self.access_hash = access_hash


@register
class AdsGetAdsPackRequest(TLRequest):
    """
    TL: adsGetAdsPack  (0x38ab0d26)
    Returns: AdsAdPack

    flags: int
    location: AdsLocation
    """
    CONSTRUCTOR_ID = 0x38ab0d26
    QUALNAME = 'adsGetAdsPack'
    _PARAMS = (
        ('flags', 'flags', 'int'),
        ('location', 'location', 'AdsLocation'),
    )
    _RESULT = 'AdsAdPack'

    def __init__(self, flags: int, location: 'TLObject'):
        self.flags = flags
        self.location = location


@register
class StatAdRequest(TLRequest):
    """
    TL: statAd  (0x9f0bbef0)
    Returns: StatAd

    id: int
    ads_location: AdsLocation
    """
    CONSTRUCTOR_ID = 0x9f0bbef0
    QUALNAME = 'statAd'
    _PARAMS = (
        ('id', 'id', 'int'),
        ('ads_location', 'adsLocation', 'AdsLocation'),
    )
    _RESULT = 'StatAd'

    def __init__(self, id: int, ads_location: 'TLObject'):
        self.id = id
        self.ads_location = ads_location


@register
class SendTwoStepVerificationCodeRequest(TLRequest):
    """
    TL: sendTwoStepVerificationCode  (0xb1db1e33)
    Returns: auth.SentCode
    """
    CONSTRUCTOR_ID = 0xb1db1e33
    QUALNAME = 'sendTwoStepVerificationCode'
    _PARAMS = (
    )
    _RESULT = 'auth.SentCode'

    def __init__(self):
        pass


@register
class VerifyTwoStepVerificationCodeRequest(TLRequest):
    """
    TL: verifyTwoStepVerificationCode  (0x57adaa15)
    Returns: Bool

    phone_code_hash: string
    phone_code: string
    """
    CONSTRUCTOR_ID = 0x57adaa15
    QUALNAME = 'verifyTwoStepVerificationCode'
    _PARAMS = (
        ('phone_code_hash', 'phone_code_hash', 'string'),
        ('phone_code', 'phone_code', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, phone_code_hash: str, phone_code: str):
        self.phone_code_hash = phone_code_hash
        self.phone_code = phone_code


@register
class StatReportAdActionPerformedRequest(TLRequest):
    """
    TL: statReportAdActionPerformed  (0xb4caaaa7)
    Returns: StatReportAdActionPerformed

    stat_ad: StatAd
    """
    CONSTRUCTOR_ID = 0xb4caaaa7
    QUALNAME = 'statReportAdActionPerformed'
    _PARAMS = (
        ('stat_ad', 'statAd', 'StatAd'),
    )
    _RESULT = 'StatReportAdActionPerformed'

    def __init__(self, stat_ad: 'TLObject'):
        self.stat_ad = stat_ad


@register
class CrashReportRequest(TLRequest):
    """
    TL: crashReport  (0x1e91a7f7)
    Returns: Bool

    flags: int
    body: bytes
    uri: string
    query_params: string
    """
    CONSTRUCTOR_ID = 0x1e91a7f7
    QUALNAME = 'crashReport'
    _PARAMS = (
        ('flags', 'flags', 'int'),
        ('body', 'body', 'bytes'),
        ('uri', 'uri', 'string'),
        ('query_params', 'queryParams', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, flags: int, body: bytes, uri: str, query_params: str):
        self.flags = flags
        self.body = body
        self.uri = uri
        self.query_params = query_params


@register
class GetPayHashRequest(TLRequest):
    """
    TL: getPayHash  (0xdeadbeaf)
    Returns: UserPayHash

    flag: int
    msg_id: int
    peer: Peer
    """
    CONSTRUCTOR_ID = 0xdeadbeaf
    QUALNAME = 'getPayHash'
    _PARAMS = (
        ('flag', 'flag', 'int'),
        ('msg_id', 'msg_id', 'int'),
        ('peer', 'peer', 'Peer'),
    )
    _RESULT = 'UserPayHash'

    def __init__(self, flag: int, msg_id: int, peer: 'TLObject'):
        self.flag = flag
        self.msg_id = msg_id
        self.peer = peer


@register
class GetLatestBuildVersionRequest(TLRequest):
    """
    TL: getLatestBuildVersion  (0x0fe439fa)
    Returns: LatestBuildVersion

    flags: int
    """
    CONSTRUCTOR_ID = 0x0fe439fa
    QUALNAME = 'getLatestBuildVersion'
    _PARAMS = (
        ('flags', 'flags', 'int'),
    )
    _RESULT = 'LatestBuildVersion'

    def __init__(self, flags: int):
        self.flags = flags


@register
class ReqPqMultiRequest(TLRequest):
    """
    TL: req_pq_multi  (0xbe7e8ef1)
    Returns: ResPQ

    nonce: int128
    """
    CONSTRUCTOR_ID = 0xbe7e8ef1
    QUALNAME = 'req_pq_multi'
    _PARAMS = (
        ('nonce', 'nonce', 'int128'),
    )
    _RESULT = 'ResPQ'

    def __init__(self, nonce: bytes):
        self.nonce = nonce


@register
class ReqDHParamsRequest(TLRequest):
    """
    TL: req_DH_params  (0xd712e4be)
    Returns: Server_DH_Params

    nonce: int128
    server_nonce: int128
    p: bytes
    q: bytes
    public_key_fingerprint: long
    encrypted_data: bytes
    """
    CONSTRUCTOR_ID = 0xd712e4be
    QUALNAME = 'req_DH_params'
    _PARAMS = (
        ('nonce', 'nonce', 'int128'),
        ('server_nonce', 'server_nonce', 'int128'),
        ('p', 'p', 'bytes'),
        ('q', 'q', 'bytes'),
        ('public_key_fingerprint', 'public_key_fingerprint', 'long'),
        ('encrypted_data', 'encrypted_data', 'bytes'),
    )
    _RESULT = 'Server_DH_Params'

    def __init__(self, nonce: bytes, server_nonce: bytes, p: bytes, q: bytes, public_key_fingerprint: int, encrypted_data: bytes):
        self.nonce = nonce
        self.server_nonce = server_nonce
        self.p = p
        self.q = q
        self.public_key_fingerprint = public_key_fingerprint
        self.encrypted_data = encrypted_data


@register
class SetClientDHParamsRequest(TLRequest):
    """
    TL: set_client_DH_params  (0xf5045f1f)
    Returns: Set_client_DH_params_answer

    nonce: int128
    server_nonce: int128
    encrypted_data: bytes
    """
    CONSTRUCTOR_ID = 0xf5045f1f
    QUALNAME = 'set_client_DH_params'
    _PARAMS = (
        ('nonce', 'nonce', 'int128'),
        ('server_nonce', 'server_nonce', 'int128'),
        ('encrypted_data', 'encrypted_data', 'bytes'),
    )
    _RESULT = 'Set_client_DH_params_answer'

    def __init__(self, nonce: bytes, server_nonce: bytes, encrypted_data: bytes):
        self.nonce = nonce
        self.server_nonce = server_nonce
        self.encrypted_data = encrypted_data


@register
class RpcDropAnswerRequest(TLRequest):
    """
    TL: rpc_drop_answer  (0x58e4a740)
    Returns: RpcDropAnswer

    req_msg_id: long
    """
    CONSTRUCTOR_ID = 0x58e4a740
    QUALNAME = 'rpc_drop_answer'
    _PARAMS = (
        ('req_msg_id', 'req_msg_id', 'long'),
    )
    _RESULT = 'RpcDropAnswer'

    def __init__(self, req_msg_id: int):
        self.req_msg_id = req_msg_id


@register
class GetFutureSaltsRequest(TLRequest):
    """
    TL: get_future_salts  (0xb921bd04)
    Returns: FutureSalts

    num: int
    """
    CONSTRUCTOR_ID = 0xb921bd04
    QUALNAME = 'get_future_salts'
    _PARAMS = (
        ('num', 'num', 'int'),
    )
    _RESULT = 'FutureSalts'

    def __init__(self, num: int):
        self.num = num


@register
class PingRequest(TLRequest):
    """
    TL: ping  (0x7abe77ec)
    Returns: Pong

    ping_id: long
    """
    CONSTRUCTOR_ID = 0x7abe77ec
    QUALNAME = 'ping'
    _PARAMS = (
        ('ping_id', 'ping_id', 'long'),
    )
    _RESULT = 'Pong'

    def __init__(self, ping_id: int):
        self.ping_id = ping_id


@register
class PingDelayDisconnectRequest(TLRequest):
    """
    TL: ping_delay_disconnect  (0xf3427b8c)
    Returns: Pong

    ping_id: long
    disconnect_delay: int
    """
    CONSTRUCTOR_ID = 0xf3427b8c
    QUALNAME = 'ping_delay_disconnect'
    _PARAMS = (
        ('ping_id', 'ping_id', 'long'),
        ('disconnect_delay', 'disconnect_delay', 'int'),
    )
    _RESULT = 'Pong'

    def __init__(self, ping_id: int, disconnect_delay: int):
        self.ping_id = ping_id
        self.disconnect_delay = disconnect_delay


@register
class DestroySessionRequest(TLRequest):
    """
    TL: destroy_session  (0xe7512126)
    Returns: DestroySessionRes

    session_id: long
    """
    CONSTRUCTOR_ID = 0xe7512126
    QUALNAME = 'destroy_session'
    _PARAMS = (
        ('session_id', 'session_id', 'long'),
    )
    _RESULT = 'DestroySessionRes'

    def __init__(self, session_id: int):
        self.session_id = session_id


@register
class HttpWaitRequest(TLRequest):
    """
    TL: http_wait  (0x9299359f)
    Returns: HttpWait

    max_delay: int
    wait_after: int
    max_wait: int
    """
    CONSTRUCTOR_ID = 0x9299359f
    QUALNAME = 'http_wait'
    _PARAMS = (
        ('max_delay', 'max_delay', 'int'),
        ('wait_after', 'wait_after', 'int'),
        ('max_wait', 'max_wait', 'int'),
    )
    _RESULT = 'HttpWait'

    def __init__(self, max_delay: int, wait_after: int, max_wait: int):
        self.max_delay = max_delay
        self.wait_after = wait_after
        self.max_wait = max_wait


@register
class DestroyAuthKeyRequest(TLRequest):
    """
    TL: destroy_auth_key  (0xd1435160)
    Returns: DestroyAuthKeyRes
    """
    CONSTRUCTOR_ID = 0xd1435160
    QUALNAME = 'destroy_auth_key'
    _PARAMS = (
    )
    _RESULT = 'DestroyAuthKeyRes'

    def __init__(self):
        pass


@register
class EitaaUpdatesExpireTokenRequest(TLRequest):
    """
    TL: eitaaUpdatesExpireToken  (0xdc252379)
    Returns: EitaaUpdatesExpireToken
    """
    CONSTRUCTOR_ID = 0xdc252379
    QUALNAME = 'eitaaUpdatesExpireToken'
    _PARAMS = (
    )
    _RESULT = 'EitaaUpdatesExpireToken'

    def __init__(self):
        pass


@register
class EitaaTokenUpdatingRequest(TLRequest):
    """
    TL: eitaaTokenUpdating  (0xdc252375)
    Returns: EitaaTokenUpdating
    """
    CONSTRUCTOR_ID = 0xdc252375
    QUALNAME = 'eitaaTokenUpdating'
    _PARAMS = (
    )
    _RESULT = 'EitaaTokenUpdating'

    def __init__(self):
        pass


from . import account, auth, bots, channels, contacts, folders, help, langpack, messages, payments, phone, photos, report, stats, stickers, updates, upload, users
