"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, TLRequest, register
from ...helpers import generate_random_long


@register
class SendCodeRequest(TLRequest):
    """
    TL: auth.sendCode  (0xa677244f)
    Returns: auth.SentCode

    phone_number: string
    api_id: int
    api_hash: string
    settings: CodeSettings
    """
    CONSTRUCTOR_ID = 0xa677244f
    QUALNAME = 'auth.sendCode'
    _PARAMS = (
        ('phone_number', 'phone_number', 'string'),
        ('api_id', 'api_id', 'int'),
        ('api_hash', 'api_hash', 'string'),
        ('settings', 'settings', 'CodeSettings'),
    )
    _RESULT = 'auth.SentCode'

    def __init__(self, phone_number: str, api_id: int, api_hash: str, settings: 'TLObject'):
        self.phone_number = phone_number
        self.api_id = api_id
        self.api_hash = api_hash
        self.settings = settings


@register
class SignUpRequest(TLRequest):
    """
    TL: auth.signUp  (0x80eee427)
    Returns: auth.Authorization

    phone_number: string
    phone_code_hash: string
    phone_code: string
    first_name: string
    last_name: string
    app_info: EitaaAppInfo
    """
    CONSTRUCTOR_ID = 0x80eee427
    QUALNAME = 'auth.signUp'
    _PARAMS = (
        ('phone_number', 'phone_number', 'string'),
        ('phone_code_hash', 'phone_code_hash', 'string'),
        ('phone_code', 'phone_code', 'string'),
        ('first_name', 'first_name', 'string'),
        ('last_name', 'last_name', 'string'),
        ('app_info', 'app_info', 'EitaaAppInfo'),
    )
    _RESULT = 'auth.Authorization'

    def __init__(self, phone_number: str, phone_code_hash: str, phone_code: str, first_name: str, last_name: str, app_info: 'TLObject'):
        self.phone_number = phone_number
        self.phone_code_hash = phone_code_hash
        self.phone_code = phone_code
        self.first_name = first_name
        self.last_name = last_name
        self.app_info = app_info


@register
class SignInRequest(TLRequest):
    """
    TL: auth.signIn  (0xbcd51581)
    Returns: auth.Authorization

    phone_number: string
    phone_code_hash: string
    phone_code: string
    """
    CONSTRUCTOR_ID = 0xbcd51581
    QUALNAME = 'auth.signIn'
    _PARAMS = (
        ('phone_number', 'phone_number', 'string'),
        ('phone_code_hash', 'phone_code_hash', 'string'),
        ('phone_code', 'phone_code', 'string'),
    )
    _RESULT = 'auth.Authorization'

    def __init__(self, phone_number: str, phone_code_hash: str, phone_code: str):
        self.phone_number = phone_number
        self.phone_code_hash = phone_code_hash
        self.phone_code = phone_code


@register
class LogOutRequest(TLRequest):
    """
    TL: auth.logOut  (0x5717da40)
    Returns: Bool
    """
    CONSTRUCTOR_ID = 0x5717da40
    QUALNAME = 'auth.logOut'
    _PARAMS = (
    )
    _RESULT = 'Bool'

    def __init__(self):
        pass


@register
class ResetAuthorizationsRequest(TLRequest):
    """
    TL: auth.resetAuthorizations  (0x9fab0d1a)
    Returns: Bool
    """
    CONSTRUCTOR_ID = 0x9fab0d1a
    QUALNAME = 'auth.resetAuthorizations'
    _PARAMS = (
    )
    _RESULT = 'Bool'

    def __init__(self):
        pass


@register
class ExportAuthorizationRequest(TLRequest):
    """
    TL: auth.exportAuthorization  (0xe5bfffcd)
    Returns: auth.ExportedAuthorization

    dc_id: int
    """
    CONSTRUCTOR_ID = 0xe5bfffcd
    QUALNAME = 'auth.exportAuthorization'
    _PARAMS = (
        ('dc_id', 'dc_id', 'int'),
    )
    _RESULT = 'auth.ExportedAuthorization'

    def __init__(self, dc_id: int):
        self.dc_id = dc_id


@register
class ImportAuthorizationRequest(TLRequest):
    """
    TL: auth.importAuthorization  (0xa57a7dad)
    Returns: auth.Authorization

    id: long
    bytes: bytes
    """
    CONSTRUCTOR_ID = 0xa57a7dad
    QUALNAME = 'auth.importAuthorization'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('bytes', 'bytes', 'bytes'),
    )
    _RESULT = 'auth.Authorization'

    def __init__(self, id: int, bytes: bytes):
        self.id = id
        self.bytes = bytes


@register
class BindTempAuthKeyRequest(TLRequest):
    """
    TL: auth.bindTempAuthKey  (0xcdd42a05)
    Returns: Bool

    perm_auth_key_id: long
    nonce: long
    expires_at: int
    encrypted_message: bytes
    """
    CONSTRUCTOR_ID = 0xcdd42a05
    QUALNAME = 'auth.bindTempAuthKey'
    _PARAMS = (
        ('perm_auth_key_id', 'perm_auth_key_id', 'long'),
        ('nonce', 'nonce', 'long'),
        ('expires_at', 'expires_at', 'int'),
        ('encrypted_message', 'encrypted_message', 'bytes'),
    )
    _RESULT = 'Bool'

    def __init__(self, perm_auth_key_id: int, nonce: int, expires_at: int, encrypted_message: bytes):
        self.perm_auth_key_id = perm_auth_key_id
        self.nonce = nonce
        self.expires_at = expires_at
        self.encrypted_message = encrypted_message


@register
class ImportBotAuthorizationRequest(TLRequest):
    """
    TL: auth.importBotAuthorization  (0x67a3ff2c)
    Returns: auth.Authorization

    flags: int
    api_id: int
    api_hash: string
    bot_auth_token: string
    """
    CONSTRUCTOR_ID = 0x67a3ff2c
    QUALNAME = 'auth.importBotAuthorization'
    _PARAMS = (
        ('flags', 'flags', 'int'),
        ('api_id', 'api_id', 'int'),
        ('api_hash', 'api_hash', 'string'),
        ('bot_auth_token', 'bot_auth_token', 'string'),
    )
    _RESULT = 'auth.Authorization'

    def __init__(self, flags: int, api_id: int, api_hash: str, bot_auth_token: str):
        self.flags = flags
        self.api_id = api_id
        self.api_hash = api_hash
        self.bot_auth_token = bot_auth_token


@register
class CheckPasswordRequest(TLRequest):
    """
    TL: auth.checkPassword  (0xd18b4d16)
    Returns: auth.Authorization

    password: InputCheckPasswordSRP
    """
    CONSTRUCTOR_ID = 0xd18b4d16
    QUALNAME = 'auth.checkPassword'
    _PARAMS = (
        ('password', 'password', 'InputCheckPasswordSRP'),
    )
    _RESULT = 'auth.Authorization'

    def __init__(self, password: 'TLObject'):
        self.password = password


@register
class CheckPassword2Request(TLRequest):
    """
    TL: auth.checkPassword2  (0x898bda1f)
    Returns: auth.Authorization

    password_hash: bytes
    phone_code: flags.0?string
    phone_number: flags.1?string
    """
    CONSTRUCTOR_ID = 0x898bda1f
    QUALNAME = 'auth.checkPassword2'
    _PARAMS = (
        ('password_hash', 'password_hash', 'bytes'),
        ('flags', 'flags', FLAGS_MARK),
        ('phone_code', 'phone_code', 'flags.0?string'),
        ('phone_number', 'phone_number', 'flags.1?string'),
    )
    _RESULT = 'auth.Authorization'

    def __init__(self, password_hash: bytes, phone_code: str = None, phone_number: str = None):
        self.password_hash = password_hash
        self.phone_code = phone_code
        self.phone_number = phone_number


@register
class RequestPasswordRecoveryRequest(TLRequest):
    """
    TL: auth.requestPasswordRecovery  (0xd897bc66)
    Returns: auth.PasswordRecovery
    """
    CONSTRUCTOR_ID = 0xd897bc66
    QUALNAME = 'auth.requestPasswordRecovery'
    _PARAMS = (
    )
    _RESULT = 'auth.PasswordRecovery'

    def __init__(self):
        pass


@register
class RequestPasswordRecoveryLayer84Request(TLRequest):
    """
    TL: auth.requestPasswordRecoveryLayer84  (0xf00cfe17)
    Returns: auth.PasswordRecovery

    phone_code: flags.0?string
    phone_number: flags.1?string
    """
    CONSTRUCTOR_ID = 0xf00cfe17
    QUALNAME = 'auth.requestPasswordRecoveryLayer84'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('phone_code', 'phone_code', 'flags.0?string'),
        ('phone_number', 'phone_number', 'flags.1?string'),
    )
    _RESULT = 'auth.PasswordRecovery'

    def __init__(self, phone_code: str = None, phone_number: str = None):
        self.phone_code = phone_code
        self.phone_number = phone_number


@register
class RecoverPasswordRequest(TLRequest):
    """
    TL: auth.recoverPassword  (0x37096c70)
    Returns: auth.Authorization

    code: string
    new_settings: flags.0?account.PasswordInputSettings
    """
    CONSTRUCTOR_ID = 0x37096c70
    QUALNAME = 'auth.recoverPassword'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('code', 'code', 'string'),
        ('new_settings', 'new_settings', 'flags.0?account.PasswordInputSettings'),
    )
    _RESULT = 'auth.Authorization'

    def __init__(self, code: str, new_settings: 'TLObject' = None):
        self.code = code
        self.new_settings = new_settings


@register
class RecoverPasswordLayer84Request(TLRequest):
    """
    TL: auth.recoverPasswordLayer84  (0xae98c7a5)
    Returns: auth.Authorization

    code: string
    phone_code: flags.0?string
    phone_number: flags.1?string
    """
    CONSTRUCTOR_ID = 0xae98c7a5
    QUALNAME = 'auth.recoverPasswordLayer84'
    _PARAMS = (
        ('code', 'code', 'string'),
        ('flags', 'flags', FLAGS_MARK),
        ('phone_code', 'phone_code', 'flags.0?string'),
        ('phone_number', 'phone_number', 'flags.1?string'),
    )
    _RESULT = 'auth.Authorization'

    def __init__(self, code: str, phone_code: str = None, phone_number: str = None):
        self.code = code
        self.phone_code = phone_code
        self.phone_number = phone_number


@register
class ResendCodeRequest(TLRequest):
    """
    TL: auth.resendCode  (0x3ef1a9bf)
    Returns: auth.SentCode

    phone_number: string
    phone_code_hash: string
    """
    CONSTRUCTOR_ID = 0x3ef1a9bf
    QUALNAME = 'auth.resendCode'
    _PARAMS = (
        ('phone_number', 'phone_number', 'string'),
        ('phone_code_hash', 'phone_code_hash', 'string'),
    )
    _RESULT = 'auth.SentCode'

    def __init__(self, phone_number: str, phone_code_hash: str):
        self.phone_number = phone_number
        self.phone_code_hash = phone_code_hash


@register
class CancelCodeRequest(TLRequest):
    """
    TL: auth.cancelCode  (0x1f040578)
    Returns: Bool

    phone_number: string
    phone_code_hash: string
    """
    CONSTRUCTOR_ID = 0x1f040578
    QUALNAME = 'auth.cancelCode'
    _PARAMS = (
        ('phone_number', 'phone_number', 'string'),
        ('phone_code_hash', 'phone_code_hash', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, phone_number: str, phone_code_hash: str):
        self.phone_number = phone_number
        self.phone_code_hash = phone_code_hash


@register
class DropTempAuthKeysRequest(TLRequest):
    """
    TL: auth.dropTempAuthKeys  (0x8e48a188)
    Returns: Bool

    except_auth_keys: Vector<long>
    """
    CONSTRUCTOR_ID = 0x8e48a188
    QUALNAME = 'auth.dropTempAuthKeys'
    _PARAMS = (
        ('except_auth_keys', 'except_auth_keys', 'Vector<long>'),
    )
    _RESULT = 'Bool'

    def __init__(self, except_auth_keys: list):
        self.except_auth_keys = except_auth_keys


@register
class ExportLoginTokenRequest(TLRequest):
    """
    TL: auth.exportLoginToken  (0xb7e085fe)
    Returns: auth.LoginToken

    api_id: int
    api_hash: string
    except_ids: Vector<long>
    """
    CONSTRUCTOR_ID = 0xb7e085fe
    QUALNAME = 'auth.exportLoginToken'
    _PARAMS = (
        ('api_id', 'api_id', 'int'),
        ('api_hash', 'api_hash', 'string'),
        ('except_ids', 'except_ids', 'Vector<long>'),
    )
    _RESULT = 'auth.LoginToken'

    def __init__(self, api_id: int, api_hash: str, except_ids: list):
        self.api_id = api_id
        self.api_hash = api_hash
        self.except_ids = except_ids


@register
class ImportLoginTokenRequest(TLRequest):
    """
    TL: auth.importLoginToken  (0x95ac5ce4)
    Returns: auth.LoginToken

    token: bytes
    """
    CONSTRUCTOR_ID = 0x95ac5ce4
    QUALNAME = 'auth.importLoginToken'
    _PARAMS = (
        ('token', 'token', 'bytes'),
    )
    _RESULT = 'auth.LoginToken'

    def __init__(self, token: bytes):
        self.token = token


@register
class AcceptLoginTokenRequest(TLRequest):
    """
    TL: auth.acceptLoginToken  (0xe894ad4d)
    Returns: Authorization

    token: bytes
    """
    CONSTRUCTOR_ID = 0xe894ad4d
    QUALNAME = 'auth.acceptLoginToken'
    _PARAMS = (
        ('token', 'token', 'bytes'),
    )
    _RESULT = 'Authorization'

    def __init__(self, token: bytes):
        self.token = token


@register
class CheckRecoveryPasswordRequest(TLRequest):
    """
    TL: auth.checkRecoveryPassword  (0x0d36bf79)
    Returns: Bool

    code: string
    """
    CONSTRUCTOR_ID = 0x0d36bf79
    QUALNAME = 'auth.checkRecoveryPassword'
    _PARAMS = (
        ('code', 'code', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, code: str):
        self.code = code
