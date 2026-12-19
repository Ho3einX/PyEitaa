"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, TLRequest, register
from ...helpers import generate_random_long


@register
class RegisterDeviceRequest(TLRequest):
    """
    TL: account.registerDevice  (0xec86017a)
    Returns: Bool

    no_muted: flags.0?true
    token_type: int
    token: string
    app_sandbox: Bool
    secret: bytes
    other_uids: Vector<long>
    """
    CONSTRUCTOR_ID = 0xec86017a
    QUALNAME = 'account.registerDevice'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('no_muted', 'no_muted', 'flags.0?true'),
        ('token_type', 'token_type', 'int'),
        ('token', 'token', 'string'),
        ('app_sandbox', 'app_sandbox', 'Bool'),
        ('secret', 'secret', 'bytes'),
        ('other_uids', 'other_uids', 'Vector<long>'),
    )
    _RESULT = 'Bool'

    def __init__(self, token_type: int, token: str, app_sandbox: bool, secret: bytes, other_uids: list, no_muted: bool = None):
        self.no_muted = no_muted
        self.token_type = token_type
        self.token = token
        self.app_sandbox = app_sandbox
        self.secret = secret
        self.other_uids = other_uids


@register
class UnregisterDeviceRequest(TLRequest):
    """
    TL: account.unregisterDevice  (0x6a0d3206)
    Returns: Bool

    token_type: int
    token: string
    other_uids: Vector<long>
    """
    CONSTRUCTOR_ID = 0x6a0d3206
    QUALNAME = 'account.unregisterDevice'
    _PARAMS = (
        ('token_type', 'token_type', 'int'),
        ('token', 'token', 'string'),
        ('other_uids', 'other_uids', 'Vector<long>'),
    )
    _RESULT = 'Bool'

    def __init__(self, token_type: int, token: str, other_uids: list):
        self.token_type = token_type
        self.token = token
        self.other_uids = other_uids


@register
class UpdateNotifySettingsRequest(TLRequest):
    """
    TL: account.updateNotifySettings  (0x84be5b93)
    Returns: Bool

    peer: InputNotifyPeer
    settings: InputPeerNotifySettings
    """
    CONSTRUCTOR_ID = 0x84be5b93
    QUALNAME = 'account.updateNotifySettings'
    _PARAMS = (
        ('peer', 'peer', 'InputNotifyPeer'),
        ('settings', 'settings', 'InputPeerNotifySettings'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject', settings: 'TLObject'):
        self.peer = peer
        self.settings = settings


@register
class GetNotifySettingsRequest(TLRequest):
    """
    TL: account.getNotifySettings  (0x12b3ad31)
    Returns: PeerNotifySettings

    peer: InputNotifyPeer
    """
    CONSTRUCTOR_ID = 0x12b3ad31
    QUALNAME = 'account.getNotifySettings'
    _PARAMS = (
        ('peer', 'peer', 'InputNotifyPeer'),
    )
    _RESULT = 'PeerNotifySettings'

    def __init__(self, peer: 'TLObject'):
        self.peer = peer


@register
class ResetNotifySettingsRequest(TLRequest):
    """
    TL: account.resetNotifySettings  (0xdb7e1747)
    Returns: Bool
    """
    CONSTRUCTOR_ID = 0xdb7e1747
    QUALNAME = 'account.resetNotifySettings'
    _PARAMS = (
    )
    _RESULT = 'Bool'

    def __init__(self):
        pass


@register
class UpdateProfileRequest(TLRequest):
    """
    TL: account.updateProfile  (0x78515775)
    Returns: User

    first_name: flags.0?string
    last_name: flags.1?string
    about: flags.2?string
    """
    CONSTRUCTOR_ID = 0x78515775
    QUALNAME = 'account.updateProfile'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('first_name', 'first_name', 'flags.0?string'),
        ('last_name', 'last_name', 'flags.1?string'),
        ('about', 'about', 'flags.2?string'),
    )
    _RESULT = 'User'

    def __init__(self, first_name: str = None, last_name: str = None, about: str = None):
        self.first_name = first_name
        self.last_name = last_name
        self.about = about


@register
class UpdateStatusRequest(TLRequest):
    """
    TL: account.updateStatus  (0x6628562c)
    Returns: Bool

    offline: Bool
    """
    CONSTRUCTOR_ID = 0x6628562c
    QUALNAME = 'account.updateStatus'
    _PARAMS = (
        ('offline', 'offline', 'Bool'),
    )
    _RESULT = 'Bool'

    def __init__(self, offline: bool):
        self.offline = offline


@register
class GetWallPapersRequest(TLRequest):
    """
    TL: account.getWallPapers  (0x07967d36)
    Returns: account.WallPapers

    hash: long
    """
    CONSTRUCTOR_ID = 0x07967d36
    QUALNAME = 'account.getWallPapers'
    _PARAMS = (
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'account.WallPapers'

    def __init__(self, hash: int):
        self.hash = hash


@register
class ReportPeerRequest(TLRequest):
    """
    TL: account.reportPeer  (0xc5ba3d86)
    Returns: Bool

    peer: InputPeer
    reason: ReportReason
    message: string
    """
    CONSTRUCTOR_ID = 0xc5ba3d86
    QUALNAME = 'account.reportPeer'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('reason', 'reason', 'ReportReason'),
        ('message', 'message', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject', reason: 'TLObject', message: str):
        self.peer = peer
        self.reason = reason
        self.message = message


@register
class CheckUsernameRequest(TLRequest):
    """
    TL: account.checkUsername  (0x2714d86c)
    Returns: Bool

    username: string
    """
    CONSTRUCTOR_ID = 0x2714d86c
    QUALNAME = 'account.checkUsername'
    _PARAMS = (
        ('username', 'username', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, username: str):
        self.username = username


@register
class UpdateUsernameRequest(TLRequest):
    """
    TL: account.updateUsername  (0x3e0bdd7c)
    Returns: User

    username: string
    """
    CONSTRUCTOR_ID = 0x3e0bdd7c
    QUALNAME = 'account.updateUsername'
    _PARAMS = (
        ('username', 'username', 'string'),
    )
    _RESULT = 'User'

    def __init__(self, username: str):
        self.username = username


@register
class GetPrivacyRequest(TLRequest):
    """
    TL: account.getPrivacy  (0xdadbc950)
    Returns: account.PrivacyRules

    key: InputPrivacyKey
    """
    CONSTRUCTOR_ID = 0xdadbc950
    QUALNAME = 'account.getPrivacy'
    _PARAMS = (
        ('key', 'key', 'InputPrivacyKey'),
    )
    _RESULT = 'account.PrivacyRules'

    def __init__(self, key: 'TLObject'):
        self.key = key


@register
class SetPrivacyRequest(TLRequest):
    """
    TL: account.setPrivacy  (0xc9f81ce8)
    Returns: account.PrivacyRules

    key: InputPrivacyKey
    rules: Vector<InputPrivacyRule>
    """
    CONSTRUCTOR_ID = 0xc9f81ce8
    QUALNAME = 'account.setPrivacy'
    _PARAMS = (
        ('key', 'key', 'InputPrivacyKey'),
        ('rules', 'rules', 'Vector<InputPrivacyRule>'),
    )
    _RESULT = 'account.PrivacyRules'

    def __init__(self, key: 'TLObject', rules: list):
        self.key = key
        self.rules = rules


@register
class DeleteAccountRequest(TLRequest):
    """
    TL: account.deleteAccount  (0x418d4e0b)
    Returns: Bool

    reason: string
    """
    CONSTRUCTOR_ID = 0x418d4e0b
    QUALNAME = 'account.deleteAccount'
    _PARAMS = (
        ('reason', 'reason', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, reason: str):
        self.reason = reason


@register
class GetAccountTTLRequest(TLRequest):
    """
    TL: account.getAccountTTL  (0x08fc711d)
    Returns: AccountDaysTTL
    """
    CONSTRUCTOR_ID = 0x08fc711d
    QUALNAME = 'account.getAccountTTL'
    _PARAMS = (
    )
    _RESULT = 'AccountDaysTTL'

    def __init__(self):
        pass


@register
class SetAccountTTLRequest(TLRequest):
    """
    TL: account.setAccountTTL  (0x2442485e)
    Returns: Bool

    ttl: AccountDaysTTL
    """
    CONSTRUCTOR_ID = 0x2442485e
    QUALNAME = 'account.setAccountTTL'
    _PARAMS = (
        ('ttl', 'ttl', 'AccountDaysTTL'),
    )
    _RESULT = 'Bool'

    def __init__(self, ttl: 'TLObject'):
        self.ttl = ttl


@register
class SendChangePhoneCodeRequest(TLRequest):
    """
    TL: account.sendChangePhoneCode  (0x82574ae5)
    Returns: auth.SentCode

    phone_number: string
    settings: CodeSettings
    """
    CONSTRUCTOR_ID = 0x82574ae5
    QUALNAME = 'account.sendChangePhoneCode'
    _PARAMS = (
        ('phone_number', 'phone_number', 'string'),
        ('settings', 'settings', 'CodeSettings'),
    )
    _RESULT = 'auth.SentCode'

    def __init__(self, phone_number: str, settings: 'TLObject'):
        self.phone_number = phone_number
        self.settings = settings


@register
class ChangePhoneRequest(TLRequest):
    """
    TL: account.changePhone  (0x70c32edb)
    Returns: User

    phone_number: string
    phone_code_hash: string
    phone_code: string
    """
    CONSTRUCTOR_ID = 0x70c32edb
    QUALNAME = 'account.changePhone'
    _PARAMS = (
        ('phone_number', 'phone_number', 'string'),
        ('phone_code_hash', 'phone_code_hash', 'string'),
        ('phone_code', 'phone_code', 'string'),
    )
    _RESULT = 'User'

    def __init__(self, phone_number: str, phone_code_hash: str, phone_code: str):
        self.phone_number = phone_number
        self.phone_code_hash = phone_code_hash
        self.phone_code = phone_code


@register
class UpdateDeviceLockedRequest(TLRequest):
    """
    TL: account.updateDeviceLocked  (0x38df3532)
    Returns: Bool

    period: int
    """
    CONSTRUCTOR_ID = 0x38df3532
    QUALNAME = 'account.updateDeviceLocked'
    _PARAMS = (
        ('period', 'period', 'int'),
    )
    _RESULT = 'Bool'

    def __init__(self, period: int):
        self.period = period


@register
class GetAuthorizationsRequest(TLRequest):
    """
    TL: account.getAuthorizations  (0xe320c158)
    Returns: account.Authorizations
    """
    CONSTRUCTOR_ID = 0xe320c158
    QUALNAME = 'account.getAuthorizations'
    _PARAMS = (
    )
    _RESULT = 'account.Authorizations'

    def __init__(self):
        pass


@register
class ResetAuthorizationRequest(TLRequest):
    """
    TL: account.resetAuthorization  (0xdf77f3bc)
    Returns: Bool

    hash: long
    """
    CONSTRUCTOR_ID = 0xdf77f3bc
    QUALNAME = 'account.resetAuthorization'
    _PARAMS = (
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'Bool'

    def __init__(self, hash: int):
        self.hash = hash


@register
class GetPasswordRequest(TLRequest):
    """
    TL: account.getPassword  (0x548a30f5)
    Returns: account.Password
    """
    CONSTRUCTOR_ID = 0x548a30f5
    QUALNAME = 'account.getPassword'
    _PARAMS = (
    )
    _RESULT = 'account.Password'

    def __init__(self):
        pass


@register
class GetPasswordLayer68Request(TLRequest):
    """
    TL: account.getPasswordLayer68  (0xd74ad174)
    Returns: account.Password

    phone_code: flags.0?string
    phone_number: flags.1?string
    """
    CONSTRUCTOR_ID = 0xd74ad174
    QUALNAME = 'account.getPasswordLayer68'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('phone_code', 'phone_code', 'flags.0?string'),
        ('phone_number', 'phone_number', 'flags.1?string'),
    )
    _RESULT = 'account.Password'

    def __init__(self, phone_code: str = None, phone_number: str = None):
        self.phone_code = phone_code
        self.phone_number = phone_number


@register
class GetPasswordSettingsRequest(TLRequest):
    """
    TL: account.getPasswordSettings  (0x9cd4eaf9)
    Returns: account.PasswordSettings

    password: InputCheckPasswordSRP
    """
    CONSTRUCTOR_ID = 0x9cd4eaf9
    QUALNAME = 'account.getPasswordSettings'
    _PARAMS = (
        ('password', 'password', 'InputCheckPasswordSRP'),
    )
    _RESULT = 'account.PasswordSettings'

    def __init__(self, password: 'TLObject'):
        self.password = password


@register
class GetPasswordSettings68Request(TLRequest):
    """
    TL: account.getPasswordSettings68  (0xbc8d11bb)
    Returns: account.PasswordSettings

    password_hash: bytes
    """
    CONSTRUCTOR_ID = 0xbc8d11bb
    QUALNAME = 'account.getPasswordSettings68'
    _PARAMS = (
        ('password_hash', 'password_hash', 'bytes'),
    )
    _RESULT = 'account.PasswordSettings'

    def __init__(self, password_hash: bytes):
        self.password_hash = password_hash


@register
class UpdatePasswordSettingsRequest(TLRequest):
    """
    TL: account.updatePasswordSettings  (0xa59b102f)
    Returns: Bool

    password: InputCheckPasswordSRP
    new_settings: account.PasswordInputSettings
    """
    CONSTRUCTOR_ID = 0xa59b102f
    QUALNAME = 'account.updatePasswordSettings'
    _PARAMS = (
        ('password', 'password', 'InputCheckPasswordSRP'),
        ('new_settings', 'new_settings', 'account.PasswordInputSettings'),
    )
    _RESULT = 'Bool'

    def __init__(self, password: 'TLObject', new_settings: 'TLObject'):
        self.password = password
        self.new_settings = new_settings


@register
class UpdatePasswordSettingsLayer68Request(TLRequest):
    """
    TL: account.updatePasswordSettingsLayer68  (0xfa7c4b86)
    Returns: Bool

    current_password_hash: bytes
    new_settings: account.PasswordInputSettings
    """
    CONSTRUCTOR_ID = 0xfa7c4b86
    QUALNAME = 'account.updatePasswordSettingsLayer68'
    _PARAMS = (
        ('current_password_hash', 'current_password_hash', 'bytes'),
        ('new_settings', 'new_settings', 'account.PasswordInputSettings'),
    )
    _RESULT = 'Bool'

    def __init__(self, current_password_hash: bytes, new_settings: 'TLObject'):
        self.current_password_hash = current_password_hash
        self.new_settings = new_settings


@register
class SendConfirmPhoneCodeRequest(TLRequest):
    """
    TL: account.sendConfirmPhoneCode  (0x1b3faa88)
    Returns: auth.SentCode

    hash: string
    settings: CodeSettings
    """
    CONSTRUCTOR_ID = 0x1b3faa88
    QUALNAME = 'account.sendConfirmPhoneCode'
    _PARAMS = (
        ('hash', 'hash', 'string'),
        ('settings', 'settings', 'CodeSettings'),
    )
    _RESULT = 'auth.SentCode'

    def __init__(self, hash: str, settings: 'TLObject'):
        self.hash = hash
        self.settings = settings


@register
class ConfirmPhoneRequest(TLRequest):
    """
    TL: account.confirmPhone  (0x5f2178c3)
    Returns: Bool

    phone_code_hash: string
    phone_code: string
    """
    CONSTRUCTOR_ID = 0x5f2178c3
    QUALNAME = 'account.confirmPhone'
    _PARAMS = (
        ('phone_code_hash', 'phone_code_hash', 'string'),
        ('phone_code', 'phone_code', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, phone_code_hash: str, phone_code: str):
        self.phone_code_hash = phone_code_hash
        self.phone_code = phone_code


@register
class GetTmpPasswordRequest(TLRequest):
    """
    TL: account.getTmpPassword  (0x449e0b51)
    Returns: account.TmpPassword

    password: InputCheckPasswordSRP
    period: int
    """
    CONSTRUCTOR_ID = 0x449e0b51
    QUALNAME = 'account.getTmpPassword'
    _PARAMS = (
        ('password', 'password', 'InputCheckPasswordSRP'),
        ('period', 'period', 'int'),
    )
    _RESULT = 'account.TmpPassword'

    def __init__(self, password: 'TLObject', period: int):
        self.password = password
        self.period = period


@register
class GetWebAuthorizationsRequest(TLRequest):
    """
    TL: account.getWebAuthorizations  (0x182e6d6f)
    Returns: account.WebAuthorizations
    """
    CONSTRUCTOR_ID = 0x182e6d6f
    QUALNAME = 'account.getWebAuthorizations'
    _PARAMS = (
    )
    _RESULT = 'account.WebAuthorizations'

    def __init__(self):
        pass


@register
class ResetWebAuthorizationRequest(TLRequest):
    """
    TL: account.resetWebAuthorization  (0x2d01b9ef)
    Returns: Bool

    hash: long
    """
    CONSTRUCTOR_ID = 0x2d01b9ef
    QUALNAME = 'account.resetWebAuthorization'
    _PARAMS = (
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'Bool'

    def __init__(self, hash: int):
        self.hash = hash


@register
class ResetWebAuthorizationsRequest(TLRequest):
    """
    TL: account.resetWebAuthorizations  (0x682d2594)
    Returns: Bool
    """
    CONSTRUCTOR_ID = 0x682d2594
    QUALNAME = 'account.resetWebAuthorizations'
    _PARAMS = (
    )
    _RESULT = 'Bool'

    def __init__(self):
        pass


@register
class GetAllSecureValuesRequest(TLRequest):
    """
    TL: account.getAllSecureValues  (0xb288bc7d)
    Returns: Vector<SecureValue>
    """
    CONSTRUCTOR_ID = 0xb288bc7d
    QUALNAME = 'account.getAllSecureValues'
    _PARAMS = (
    )
    _RESULT = 'Vector<SecureValue>'

    def __init__(self):
        pass


@register
class GetSecureValueRequest(TLRequest):
    """
    TL: account.getSecureValue  (0x73665bc2)
    Returns: Vector<SecureValue>

    types: Vector<SecureValueType>
    """
    CONSTRUCTOR_ID = 0x73665bc2
    QUALNAME = 'account.getSecureValue'
    _PARAMS = (
        ('types', 'types', 'Vector<SecureValueType>'),
    )
    _RESULT = 'Vector<SecureValue>'

    def __init__(self, types: list):
        self.types = types


@register
class SaveSecureValueRequest(TLRequest):
    """
    TL: account.saveSecureValue  (0x899fe31d)
    Returns: SecureValue

    value: InputSecureValue
    secure_secret_id: long
    """
    CONSTRUCTOR_ID = 0x899fe31d
    QUALNAME = 'account.saveSecureValue'
    _PARAMS = (
        ('value', 'value', 'InputSecureValue'),
        ('secure_secret_id', 'secure_secret_id', 'long'),
    )
    _RESULT = 'SecureValue'

    def __init__(self, value: 'TLObject', secure_secret_id: int):
        self.value = value
        self.secure_secret_id = secure_secret_id


@register
class DeleteSecureValueRequest(TLRequest):
    """
    TL: account.deleteSecureValue  (0xb880bc4b)
    Returns: Bool

    types: Vector<SecureValueType>
    """
    CONSTRUCTOR_ID = 0xb880bc4b
    QUALNAME = 'account.deleteSecureValue'
    _PARAMS = (
        ('types', 'types', 'Vector<SecureValueType>'),
    )
    _RESULT = 'Bool'

    def __init__(self, types: list):
        self.types = types


@register
class GetAuthorizationFormRequest(TLRequest):
    """
    TL: account.getAuthorizationForm  (0xa929597a)
    Returns: account.AuthorizationForm

    bot_id: long
    scope: string
    public_key: string
    """
    CONSTRUCTOR_ID = 0xa929597a
    QUALNAME = 'account.getAuthorizationForm'
    _PARAMS = (
        ('bot_id', 'bot_id', 'long'),
        ('scope', 'scope', 'string'),
        ('public_key', 'public_key', 'string'),
    )
    _RESULT = 'account.AuthorizationForm'

    def __init__(self, bot_id: int, scope: str, public_key: str):
        self.bot_id = bot_id
        self.scope = scope
        self.public_key = public_key


@register
class AcceptAuthorizationRequest(TLRequest):
    """
    TL: account.acceptAuthorization  (0xf3ed4c73)
    Returns: Bool

    bot_id: long
    scope: string
    public_key: string
    value_hashes: Vector<SecureValueHash>
    credentials: SecureCredentialsEncrypted
    """
    CONSTRUCTOR_ID = 0xf3ed4c73
    QUALNAME = 'account.acceptAuthorization'
    _PARAMS = (
        ('bot_id', 'bot_id', 'long'),
        ('scope', 'scope', 'string'),
        ('public_key', 'public_key', 'string'),
        ('value_hashes', 'value_hashes', 'Vector<SecureValueHash>'),
        ('credentials', 'credentials', 'SecureCredentialsEncrypted'),
    )
    _RESULT = 'Bool'

    def __init__(self, bot_id: int, scope: str, public_key: str, value_hashes: list, credentials: 'TLObject'):
        self.bot_id = bot_id
        self.scope = scope
        self.public_key = public_key
        self.value_hashes = value_hashes
        self.credentials = credentials


@register
class SendVerifyPhoneCodeRequest(TLRequest):
    """
    TL: account.sendVerifyPhoneCode  (0xa5a356f9)
    Returns: auth.SentCode

    phone_number: string
    settings: CodeSettings
    """
    CONSTRUCTOR_ID = 0xa5a356f9
    QUALNAME = 'account.sendVerifyPhoneCode'
    _PARAMS = (
        ('phone_number', 'phone_number', 'string'),
        ('settings', 'settings', 'CodeSettings'),
    )
    _RESULT = 'auth.SentCode'

    def __init__(self, phone_number: str, settings: 'TLObject'):
        self.phone_number = phone_number
        self.settings = settings


@register
class VerifyPhoneRequest(TLRequest):
    """
    TL: account.verifyPhone  (0x4dd3a7f6)
    Returns: Bool

    phone_number: string
    phone_code_hash: string
    phone_code: string
    """
    CONSTRUCTOR_ID = 0x4dd3a7f6
    QUALNAME = 'account.verifyPhone'
    _PARAMS = (
        ('phone_number', 'phone_number', 'string'),
        ('phone_code_hash', 'phone_code_hash', 'string'),
        ('phone_code', 'phone_code', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, phone_number: str, phone_code_hash: str, phone_code: str):
        self.phone_number = phone_number
        self.phone_code_hash = phone_code_hash
        self.phone_code = phone_code


@register
class SendVerifyEmailCodeRequest(TLRequest):
    """
    TL: account.sendVerifyEmailCode  (0x7011509f)
    Returns: account.SentEmailCode

    email: string
    """
    CONSTRUCTOR_ID = 0x7011509f
    QUALNAME = 'account.sendVerifyEmailCode'
    _PARAMS = (
        ('email', 'email', 'string'),
    )
    _RESULT = 'account.SentEmailCode'

    def __init__(self, email: str):
        self.email = email


@register
class VerifyEmailRequest(TLRequest):
    """
    TL: account.verifyEmail  (0xecba39db)
    Returns: Bool

    email: string
    code: string
    """
    CONSTRUCTOR_ID = 0xecba39db
    QUALNAME = 'account.verifyEmail'
    _PARAMS = (
        ('email', 'email', 'string'),
        ('code', 'code', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, email: str, code: str):
        self.email = email
        self.code = code


@register
class InitTakeoutSessionRequest(TLRequest):
    """
    TL: account.initTakeoutSession  (0xf05b4804)
    Returns: account.Takeout

    contacts: flags.0?true
    message_users: flags.1?true
    message_chats: flags.2?true
    message_megagroups: flags.3?true
    message_channels: flags.4?true
    files: flags.5?true
    file_max_size: flags.5?int
    """
    CONSTRUCTOR_ID = 0xf05b4804
    QUALNAME = 'account.initTakeoutSession'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('contacts', 'contacts', 'flags.0?true'),
        ('message_users', 'message_users', 'flags.1?true'),
        ('message_chats', 'message_chats', 'flags.2?true'),
        ('message_megagroups', 'message_megagroups', 'flags.3?true'),
        ('message_channels', 'message_channels', 'flags.4?true'),
        ('files', 'files', 'flags.5?true'),
        ('file_max_size', 'file_max_size', 'flags.5?int'),
    )
    _RESULT = 'account.Takeout'

    def __init__(self, contacts: bool = None, message_users: bool = None, message_chats: bool = None, message_megagroups: bool = None, message_channels: bool = None, files: bool = None, file_max_size: int = None):
        self.contacts = contacts
        self.message_users = message_users
        self.message_chats = message_chats
        self.message_megagroups = message_megagroups
        self.message_channels = message_channels
        self.files = files
        self.file_max_size = file_max_size


@register
class FinishTakeoutSessionRequest(TLRequest):
    """
    TL: account.finishTakeoutSession  (0x1d2652ee)
    Returns: Bool

    success: flags.0?true
    """
    CONSTRUCTOR_ID = 0x1d2652ee
    QUALNAME = 'account.finishTakeoutSession'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('success', 'success', 'flags.0?true'),
    )
    _RESULT = 'Bool'

    def __init__(self, success: bool = None):
        self.success = success


@register
class ConfirmPasswordEmailRequest(TLRequest):
    """
    TL: account.confirmPasswordEmail  (0x8fdf1920)
    Returns: Bool

    code: string
    """
    CONSTRUCTOR_ID = 0x8fdf1920
    QUALNAME = 'account.confirmPasswordEmail'
    _PARAMS = (
        ('code', 'code', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, code: str):
        self.code = code


@register
class ResendPasswordEmailRequest(TLRequest):
    """
    TL: account.resendPasswordEmail  (0x7a7f2a15)
    Returns: Bool
    """
    CONSTRUCTOR_ID = 0x7a7f2a15
    QUALNAME = 'account.resendPasswordEmail'
    _PARAMS = (
    )
    _RESULT = 'Bool'

    def __init__(self):
        pass


@register
class CancelPasswordEmailRequest(TLRequest):
    """
    TL: account.cancelPasswordEmail  (0xc1cbd5b6)
    Returns: Bool
    """
    CONSTRUCTOR_ID = 0xc1cbd5b6
    QUALNAME = 'account.cancelPasswordEmail'
    _PARAMS = (
    )
    _RESULT = 'Bool'

    def __init__(self):
        pass


@register
class GetContactSignUpNotificationRequest(TLRequest):
    """
    TL: account.getContactSignUpNotification  (0x9f07c728)
    Returns: Bool
    """
    CONSTRUCTOR_ID = 0x9f07c728
    QUALNAME = 'account.getContactSignUpNotification'
    _PARAMS = (
    )
    _RESULT = 'Bool'

    def __init__(self):
        pass


@register
class SetContactSignUpNotificationRequest(TLRequest):
    """
    TL: account.setContactSignUpNotification  (0xcff43f61)
    Returns: Bool

    silent: Bool
    """
    CONSTRUCTOR_ID = 0xcff43f61
    QUALNAME = 'account.setContactSignUpNotification'
    _PARAMS = (
        ('silent', 'silent', 'Bool'),
    )
    _RESULT = 'Bool'

    def __init__(self, silent: bool):
        self.silent = silent


@register
class GetNotifyExceptionsRequest(TLRequest):
    """
    TL: account.getNotifyExceptions  (0x53577479)
    Returns: Updates

    compare_sound: flags.1?true
    peer: flags.0?InputNotifyPeer
    """
    CONSTRUCTOR_ID = 0x53577479
    QUALNAME = 'account.getNotifyExceptions'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('compare_sound', 'compare_sound', 'flags.1?true'),
        ('peer', 'peer', 'flags.0?InputNotifyPeer'),
    )
    _RESULT = 'Updates'

    def __init__(self, compare_sound: bool = None, peer: 'TLObject' = None):
        self.compare_sound = compare_sound
        self.peer = peer


@register
class GetWallPaperRequest(TLRequest):
    """
    TL: account.getWallPaper  (0xfc8ddbea)
    Returns: WallPaper

    wallpaper: InputWallPaper
    """
    CONSTRUCTOR_ID = 0xfc8ddbea
    QUALNAME = 'account.getWallPaper'
    _PARAMS = (
        ('wallpaper', 'wallpaper', 'InputWallPaper'),
    )
    _RESULT = 'WallPaper'

    def __init__(self, wallpaper: 'TLObject'):
        self.wallpaper = wallpaper


@register
class UploadWallPaperRequest(TLRequest):
    """
    TL: account.uploadWallPaper  (0xdd853661)
    Returns: WallPaper

    file: InputFile
    mime_type: string
    settings: WallPaperSettings
    """
    CONSTRUCTOR_ID = 0xdd853661
    QUALNAME = 'account.uploadWallPaper'
    _PARAMS = (
        ('file', 'file', 'InputFile'),
        ('mime_type', 'mime_type', 'string'),
        ('settings', 'settings', 'WallPaperSettings'),
    )
    _RESULT = 'WallPaper'

    def __init__(self, file: 'TLObject', mime_type: str, settings: 'TLObject'):
        self.file = file
        self.mime_type = mime_type
        self.settings = settings


@register
class SaveWallPaperRequest(TLRequest):
    """
    TL: account.saveWallPaper  (0x6c5a5b37)
    Returns: Bool

    wallpaper: InputWallPaper
    unsave: Bool
    settings: WallPaperSettings
    """
    CONSTRUCTOR_ID = 0x6c5a5b37
    QUALNAME = 'account.saveWallPaper'
    _PARAMS = (
        ('wallpaper', 'wallpaper', 'InputWallPaper'),
        ('unsave', 'unsave', 'Bool'),
        ('settings', 'settings', 'WallPaperSettings'),
    )
    _RESULT = 'Bool'

    def __init__(self, wallpaper: 'TLObject', unsave: bool, settings: 'TLObject'):
        self.wallpaper = wallpaper
        self.unsave = unsave
        self.settings = settings


@register
class InstallWallPaperRequest(TLRequest):
    """
    TL: account.installWallPaper  (0xfeed5769)
    Returns: Bool

    wallpaper: InputWallPaper
    settings: WallPaperSettings
    """
    CONSTRUCTOR_ID = 0xfeed5769
    QUALNAME = 'account.installWallPaper'
    _PARAMS = (
        ('wallpaper', 'wallpaper', 'InputWallPaper'),
        ('settings', 'settings', 'WallPaperSettings'),
    )
    _RESULT = 'Bool'

    def __init__(self, wallpaper: 'TLObject', settings: 'TLObject'):
        self.wallpaper = wallpaper
        self.settings = settings


@register
class ResetWallPapersRequest(TLRequest):
    """
    TL: account.resetWallPapers  (0xbb3b9804)
    Returns: Bool
    """
    CONSTRUCTOR_ID = 0xbb3b9804
    QUALNAME = 'account.resetWallPapers'
    _PARAMS = (
    )
    _RESULT = 'Bool'

    def __init__(self):
        pass


@register
class GetAutoDownloadSettingsRequest(TLRequest):
    """
    TL: account.getAutoDownloadSettings  (0x56da0b3f)
    Returns: account.AutoDownloadSettings
    """
    CONSTRUCTOR_ID = 0x56da0b3f
    QUALNAME = 'account.getAutoDownloadSettings'
    _PARAMS = (
    )
    _RESULT = 'account.AutoDownloadSettings'

    def __init__(self):
        pass


@register
class SaveAutoDownloadSettingsRequest(TLRequest):
    """
    TL: account.saveAutoDownloadSettings  (0x76f36233)
    Returns: Bool

    low: flags.0?true
    high: flags.1?true
    settings: AutoDownloadSettings
    """
    CONSTRUCTOR_ID = 0x76f36233
    QUALNAME = 'account.saveAutoDownloadSettings'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('low', 'low', 'flags.0?true'),
        ('high', 'high', 'flags.1?true'),
        ('settings', 'settings', 'AutoDownloadSettings'),
    )
    _RESULT = 'Bool'

    def __init__(self, settings: 'TLObject', low: bool = None, high: bool = None):
        self.low = low
        self.high = high
        self.settings = settings


@register
class UploadThemeRequest(TLRequest):
    """
    TL: account.uploadTheme  (0x1c3db333)
    Returns: Document

    file: InputFile
    thumb: flags.0?InputFile
    file_name: string
    mime_type: string
    """
    CONSTRUCTOR_ID = 0x1c3db333
    QUALNAME = 'account.uploadTheme'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('file', 'file', 'InputFile'),
        ('thumb', 'thumb', 'flags.0?InputFile'),
        ('file_name', 'file_name', 'string'),
        ('mime_type', 'mime_type', 'string'),
    )
    _RESULT = 'Document'

    def __init__(self, file: 'TLObject', file_name: str, mime_type: str, thumb: 'TLObject' = None):
        self.file = file
        self.thumb = thumb
        self.file_name = file_name
        self.mime_type = mime_type


@register
class CreateThemeRequest(TLRequest):
    """
    TL: account.createTheme  (0x8432c21f)
    Returns: Theme

    slug: string
    title: string
    document: flags.2?InputDocument
    settings: flags.3?InputThemeSettings
    """
    CONSTRUCTOR_ID = 0x8432c21f
    QUALNAME = 'account.createTheme'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('slug', 'slug', 'string'),
        ('title', 'title', 'string'),
        ('document', 'document', 'flags.2?InputDocument'),
        ('settings', 'settings', 'flags.3?InputThemeSettings'),
    )
    _RESULT = 'Theme'

    def __init__(self, slug: str, title: str, document: 'TLObject' = None, settings: 'TLObject' = None):
        self.slug = slug
        self.title = title
        self.document = document
        self.settings = settings


@register
class UpdateThemeRequest(TLRequest):
    """
    TL: account.updateTheme  (0x5cb367d5)
    Returns: Theme

    format: string
    theme: InputTheme
    slug: flags.0?string
    title: flags.1?string
    document: flags.2?InputDocument
    settings: flags.3?InputThemeSettings
    """
    CONSTRUCTOR_ID = 0x5cb367d5
    QUALNAME = 'account.updateTheme'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('format', 'format', 'string'),
        ('theme', 'theme', 'InputTheme'),
        ('slug', 'slug', 'flags.0?string'),
        ('title', 'title', 'flags.1?string'),
        ('document', 'document', 'flags.2?InputDocument'),
        ('settings', 'settings', 'flags.3?InputThemeSettings'),
    )
    _RESULT = 'Theme'

    def __init__(self, format: str, theme: 'TLObject', slug: str = None, title: str = None, document: 'TLObject' = None, settings: 'TLObject' = None):
        self.format = format
        self.theme = theme
        self.slug = slug
        self.title = title
        self.document = document
        self.settings = settings


@register
class SaveThemeRequest(TLRequest):
    """
    TL: account.saveTheme  (0xf257106c)
    Returns: Bool

    theme: InputTheme
    unsave: Bool
    """
    CONSTRUCTOR_ID = 0xf257106c
    QUALNAME = 'account.saveTheme'
    _PARAMS = (
        ('theme', 'theme', 'InputTheme'),
        ('unsave', 'unsave', 'Bool'),
    )
    _RESULT = 'Bool'

    def __init__(self, theme: 'TLObject', unsave: bool):
        self.theme = theme
        self.unsave = unsave


@register
class InstallThemeRequest(TLRequest):
    """
    TL: account.installTheme  (0x7ae43737)
    Returns: Bool

    dark: flags.0?true
    format: flags.1?string
    theme: flags.1?InputTheme
    """
    CONSTRUCTOR_ID = 0x7ae43737
    QUALNAME = 'account.installTheme'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('dark', 'dark', 'flags.0?true'),
        ('format', 'format', 'flags.1?string'),
        ('theme', 'theme', 'flags.1?InputTheme'),
    )
    _RESULT = 'Bool'

    def __init__(self, dark: bool = None, format: str = None, theme: 'TLObject' = None):
        self.dark = dark
        self.format = format
        self.theme = theme


@register
class GetThemeRequest(TLRequest):
    """
    TL: account.getTheme  (0x8d9d742b)
    Returns: Theme

    format: string
    theme: InputTheme
    document_id: long
    """
    CONSTRUCTOR_ID = 0x8d9d742b
    QUALNAME = 'account.getTheme'
    _PARAMS = (
        ('format', 'format', 'string'),
        ('theme', 'theme', 'InputTheme'),
        ('document_id', 'document_id', 'long'),
    )
    _RESULT = 'Theme'

    def __init__(self, format: str, theme: 'TLObject', document_id: int):
        self.format = format
        self.theme = theme
        self.document_id = document_id


@register
class GetThemesRequest(TLRequest):
    """
    TL: account.getThemes  (0x7206e458)
    Returns: account.Themes

    format: string
    hash: long
    """
    CONSTRUCTOR_ID = 0x7206e458
    QUALNAME = 'account.getThemes'
    _PARAMS = (
        ('format', 'format', 'string'),
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'account.Themes'

    def __init__(self, format: str, hash: int):
        self.format = format
        self.hash = hash


@register
class SetContentSettingsRequest(TLRequest):
    """
    TL: account.setContentSettings  (0xb574b16b)
    Returns: Bool

    sensitive_enabled: flags.0?true
    """
    CONSTRUCTOR_ID = 0xb574b16b
    QUALNAME = 'account.setContentSettings'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('sensitive_enabled', 'sensitive_enabled', 'flags.0?true'),
    )
    _RESULT = 'Bool'

    def __init__(self, sensitive_enabled: bool = None):
        self.sensitive_enabled = sensitive_enabled


@register
class GetContentSettingsRequest(TLRequest):
    """
    TL: account.getContentSettings  (0x8b9b4dae)
    Returns: account.ContentSettings
    """
    CONSTRUCTOR_ID = 0x8b9b4dae
    QUALNAME = 'account.getContentSettings'
    _PARAMS = (
    )
    _RESULT = 'account.ContentSettings'

    def __init__(self):
        pass


@register
class GetMultiWallPapersRequest(TLRequest):
    """
    TL: account.getMultiWallPapers  (0x65ad71dc)
    Returns: Vector<WallPaper>

    wallpapers: Vector<InputWallPaper>
    """
    CONSTRUCTOR_ID = 0x65ad71dc
    QUALNAME = 'account.getMultiWallPapers'
    _PARAMS = (
        ('wallpapers', 'wallpapers', 'Vector<InputWallPaper>'),
    )
    _RESULT = 'Vector<WallPaper>'

    def __init__(self, wallpapers: list):
        self.wallpapers = wallpapers


@register
class GetGlobalPrivacySettingsRequest(TLRequest):
    """
    TL: account.getGlobalPrivacySettings  (0xeb2b4cf6)
    Returns: GlobalPrivacySettings
    """
    CONSTRUCTOR_ID = 0xeb2b4cf6
    QUALNAME = 'account.getGlobalPrivacySettings'
    _PARAMS = (
    )
    _RESULT = 'GlobalPrivacySettings'

    def __init__(self):
        pass


@register
class SetGlobalPrivacySettingsRequest(TLRequest):
    """
    TL: account.setGlobalPrivacySettings  (0x1edaaac2)
    Returns: GlobalPrivacySettings

    settings: GlobalPrivacySettings
    """
    CONSTRUCTOR_ID = 0x1edaaac2
    QUALNAME = 'account.setGlobalPrivacySettings'
    _PARAMS = (
        ('settings', 'settings', 'GlobalPrivacySettings'),
    )
    _RESULT = 'GlobalPrivacySettings'

    def __init__(self, settings: 'TLObject'):
        self.settings = settings


@register
class ReportProfilePhotoRequest(TLRequest):
    """
    TL: account.reportProfilePhoto  (0xfa8cc6f5)
    Returns: Bool

    peer: InputPeer
    photo_id: InputPhoto
    reason: ReportReason
    message: string
    """
    CONSTRUCTOR_ID = 0xfa8cc6f5
    QUALNAME = 'account.reportProfilePhoto'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('photo_id', 'photo_id', 'InputPhoto'),
        ('reason', 'reason', 'ReportReason'),
        ('message', 'message', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject', photo_id: 'TLObject', reason: 'TLObject', message: str):
        self.peer = peer
        self.photo_id = photo_id
        self.reason = reason
        self.message = message


@register
class ResetPasswordRequest(TLRequest):
    """
    TL: account.resetPassword  (0x9308ce1b)
    Returns: account.ResetPasswordResult
    """
    CONSTRUCTOR_ID = 0x9308ce1b
    QUALNAME = 'account.resetPassword'
    _PARAMS = (
    )
    _RESULT = 'account.ResetPasswordResult'

    def __init__(self):
        pass


@register
class DeclinePasswordResetRequest(TLRequest):
    """
    TL: account.declinePasswordReset  (0x4c9409f6)
    Returns: Bool
    """
    CONSTRUCTOR_ID = 0x4c9409f6
    QUALNAME = 'account.declinePasswordReset'
    _PARAMS = (
    )
    _RESULT = 'Bool'

    def __init__(self):
        pass


@register
class GetChatThemesRequest(TLRequest):
    """
    TL: account.getChatThemes  (0xd6d71d7b)
    Returns: account.ChatThemes

    hash: int
    """
    CONSTRUCTOR_ID = 0xd6d71d7b
    QUALNAME = 'account.getChatThemes'
    _PARAMS = (
        ('hash', 'hash', 'int'),
    )
    _RESULT = 'account.ChatThemes'

    def __init__(self, hash: int):
        self.hash = hash
