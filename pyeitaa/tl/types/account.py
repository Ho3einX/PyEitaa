"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, register


@register
class PrivacyRules(TLObject):
    """
    TL: account.privacyRules  (0x50a04e45)
    Type: account.PrivacyRules

    rules: Vector<PrivacyRule>
    chats: Vector<Chat>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x50a04e45
    QUALNAME = 'account.privacyRules'
    _PARAMS = (
        ('rules', 'rules', 'Vector<PrivacyRule>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, rules: list, chats: list, users: list):
        self.rules = rules
        self.chats = chats
        self.users = users


@register
class Authorizations(TLObject):
    """
    TL: account.authorizations  (0x1250abde)
    Type: account.Authorizations

    authorizations: Vector<Authorization>
    """
    CONSTRUCTOR_ID = 0x1250abde
    QUALNAME = 'account.authorizations'
    _PARAMS = (
        ('authorizations', 'authorizations', 'Vector<Authorization>'),
    )

    def __init__(self, authorizations: list):
        self.authorizations = authorizations


@register
class Password(TLObject):
    """
    TL: account.password  (0x185b184f)
    Type: account.Password

    has_recovery: flags.0?true
    has_secure_values: flags.1?true
    has_password: flags.2?true
    current_algo: flags.2?PasswordKdfAlgo
    srp_b: flags.2?bytes
    srp_id: flags.2?long
    hint: flags.3?string
    email_unconfirmed_pattern: flags.4?string
    new_algo: PasswordKdfAlgo
    new_secure_algo: SecurePasswordKdfAlgo
    secure_random: bytes
    pending_reset_date: flags.5?int
    """
    CONSTRUCTOR_ID = 0x185b184f
    QUALNAME = 'account.password'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('has_recovery', 'has_recovery', 'flags.0?true'),
        ('has_secure_values', 'has_secure_values', 'flags.1?true'),
        ('has_password', 'has_password', 'flags.2?true'),
        ('current_algo', 'current_algo', 'flags.2?PasswordKdfAlgo'),
        ('srp_b', 'srp_B', 'flags.2?bytes'),
        ('srp_id', 'srp_id', 'flags.2?long'),
        ('hint', 'hint', 'flags.3?string'),
        ('email_unconfirmed_pattern', 'email_unconfirmed_pattern', 'flags.4?string'),
        ('new_algo', 'new_algo', 'PasswordKdfAlgo'),
        ('new_secure_algo', 'new_secure_algo', 'SecurePasswordKdfAlgo'),
        ('secure_random', 'secure_random', 'bytes'),
        ('pending_reset_date', 'pending_reset_date', 'flags.5?int'),
    )

    def __init__(self, new_algo: 'TLObject', new_secure_algo: 'TLObject', secure_random: bytes, has_recovery: bool = None, has_secure_values: bool = None, has_password: bool = None, current_algo: 'TLObject' = None, srp_b: bytes = None, srp_id: int = None, hint: str = None, email_unconfirmed_pattern: str = None, pending_reset_date: int = None):
        self.has_recovery = has_recovery
        self.has_secure_values = has_secure_values
        self.has_password = has_password
        self.current_algo = current_algo
        self.srp_b = srp_b
        self.srp_id = srp_id
        self.hint = hint
        self.email_unconfirmed_pattern = email_unconfirmed_pattern
        self.new_algo = new_algo
        self.new_secure_algo = new_secure_algo
        self.secure_random = secure_random
        self.pending_reset_date = pending_reset_date


@register
class Password2(TLObject):
    """
    TL: account.password2  (0xca39b447)
    Type: account.Password2

    has_recovery: flags.0?true
    has_secure_values: flags.1?true
    current_salt: bytes
    new_salt: bytes
    new_secure_salt: bytes
    secure_random: bytes
    hint: string
    email_unconfirmed_pattern: string
    """
    CONSTRUCTOR_ID = 0xca39b447
    QUALNAME = 'account.password2'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('has_recovery', 'has_recovery', 'flags.0?true'),
        ('has_secure_values', 'has_secure_values', 'flags.1?true'),
        ('current_salt', 'current_salt', 'bytes'),
        ('new_salt', 'new_salt', 'bytes'),
        ('new_secure_salt', 'new_secure_salt', 'bytes'),
        ('secure_random', 'secure_random', 'bytes'),
        ('hint', 'hint', 'string'),
        ('email_unconfirmed_pattern', 'email_unconfirmed_pattern', 'string'),
    )

    def __init__(self, current_salt: bytes, new_salt: bytes, new_secure_salt: bytes, secure_random: bytes, hint: str, email_unconfirmed_pattern: str, has_recovery: bool = None, has_secure_values: bool = None):
        self.has_recovery = has_recovery
        self.has_secure_values = has_secure_values
        self.current_salt = current_salt
        self.new_salt = new_salt
        self.new_secure_salt = new_secure_salt
        self.secure_random = secure_random
        self.hint = hint
        self.email_unconfirmed_pattern = email_unconfirmed_pattern


@register
class PasswordSettings(TLObject):
    """
    TL: account.passwordSettings  (0x9a5c33e5)
    Type: account.PasswordSettings

    email: flags.0?string
    secure_settings: flags.1?SecureSecretSettings
    """
    CONSTRUCTOR_ID = 0x9a5c33e5
    QUALNAME = 'account.passwordSettings'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('email', 'email', 'flags.0?string'),
        ('secure_settings', 'secure_settings', 'flags.1?SecureSecretSettings'),
    )

    def __init__(self, email: str = None, secure_settings: 'TLObject' = None):
        self.email = email
        self.secure_settings = secure_settings


@register
class PasswordSettings68(TLObject):
    """
    TL: account.passwordSettings68  (0x7bd9c3f1)
    Type: account.PasswordSettings

    email: flags.0?string
    secure_salt: flags.1?string
    secure_secret: flags.2?string
    secure_secret_id: flags.3?string
    """
    CONSTRUCTOR_ID = 0x7bd9c3f1
    QUALNAME = 'account.passwordSettings68'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('email', 'email', 'flags.0?string'),
        ('secure_salt', 'secure_salt', 'flags.1?string'),
        ('secure_secret', 'secure_secret', 'flags.2?string'),
        ('secure_secret_id', 'secure_secret_id', 'flags.3?string'),
    )

    def __init__(self, email: str = None, secure_salt: str = None, secure_secret: str = None, secure_secret_id: str = None):
        self.email = email
        self.secure_salt = secure_salt
        self.secure_secret = secure_secret
        self.secure_secret_id = secure_secret_id


@register
class PasswordInputSettings(TLObject):
    """
    TL: account.passwordInputSettings  (0xc23727c9)
    Type: account.PasswordInputSettings

    new_algo: flags.0?PasswordKdfAlgo
    new_password_hash: flags.0?bytes
    hint: flags.0?string
    email: flags.1?string
    new_secure_settings: flags.2?SecureSecretSettings
    """
    CONSTRUCTOR_ID = 0xc23727c9
    QUALNAME = 'account.passwordInputSettings'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('new_algo', 'new_algo', 'flags.0?PasswordKdfAlgo'),
        ('new_password_hash', 'new_password_hash', 'flags.0?bytes'),
        ('hint', 'hint', 'flags.0?string'),
        ('email', 'email', 'flags.1?string'),
        ('new_secure_settings', 'new_secure_settings', 'flags.2?SecureSecretSettings'),
    )

    def __init__(self, new_algo: 'TLObject' = None, new_password_hash: bytes = None, hint: str = None, email: str = None, new_secure_settings: 'TLObject' = None):
        self.new_algo = new_algo
        self.new_password_hash = new_password_hash
        self.hint = hint
        self.email = email
        self.new_secure_settings = new_secure_settings


@register
class PasswordInputSettingsLayer68(TLObject):
    """
    TL: account.passwordInputSettingsLayer68  (0x21ffa60d)
    Type: account.PasswordInputSettings

    new_salt: flags.0?bytes
    new_password_hash: flags.0?bytes
    hint: flags.0?string
    email: flags.1?string
    new_secure_salt: flags.2?bytes
    new_secure_secret: flags.2?bytes
    new_secure_secret_id: flags.2?long
    """
    CONSTRUCTOR_ID = 0x21ffa60d
    QUALNAME = 'account.passwordInputSettingsLayer68'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('new_salt', 'new_salt', 'flags.0?bytes'),
        ('new_password_hash', 'new_password_hash', 'flags.0?bytes'),
        ('hint', 'hint', 'flags.0?string'),
        ('email', 'email', 'flags.1?string'),
        ('new_secure_salt', 'new_secure_salt', 'flags.2?bytes'),
        ('new_secure_secret', 'new_secure_secret', 'flags.2?bytes'),
        ('new_secure_secret_id', 'new_secure_secret_id', 'flags.2?long'),
    )

    def __init__(self, new_salt: bytes = None, new_password_hash: bytes = None, hint: str = None, email: str = None, new_secure_salt: bytes = None, new_secure_secret: bytes = None, new_secure_secret_id: int = None):
        self.new_salt = new_salt
        self.new_password_hash = new_password_hash
        self.hint = hint
        self.email = email
        self.new_secure_salt = new_secure_salt
        self.new_secure_secret = new_secure_secret
        self.new_secure_secret_id = new_secure_secret_id


@register
class TmpPassword(TLObject):
    """
    TL: account.tmpPassword  (0xdb64fd34)
    Type: account.TmpPassword

    tmp_password: bytes
    valid_until: int
    """
    CONSTRUCTOR_ID = 0xdb64fd34
    QUALNAME = 'account.tmpPassword'
    _PARAMS = (
        ('tmp_password', 'tmp_password', 'bytes'),
        ('valid_until', 'valid_until', 'int'),
    )

    def __init__(self, tmp_password: bytes, valid_until: int):
        self.tmp_password = tmp_password
        self.valid_until = valid_until


@register
class WebAuthorizations(TLObject):
    """
    TL: account.webAuthorizations  (0xed56c9fc)
    Type: account.WebAuthorizations

    authorizations: Vector<WebAuthorization>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0xed56c9fc
    QUALNAME = 'account.webAuthorizations'
    _PARAMS = (
        ('authorizations', 'authorizations', 'Vector<WebAuthorization>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, authorizations: list, users: list):
        self.authorizations = authorizations
        self.users = users


@register
class AuthorizationForm(TLObject):
    """
    TL: account.authorizationForm  (0xad2e1cd8)
    Type: account.AuthorizationForm

    required_types: Vector<SecureRequiredType>
    values: Vector<SecureValue>
    errors: Vector<SecureValueError>
    users: Vector<User>
    privacy_policy_url: flags.0?string
    """
    CONSTRUCTOR_ID = 0xad2e1cd8
    QUALNAME = 'account.authorizationForm'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('required_types', 'required_types', 'Vector<SecureRequiredType>'),
        ('values', 'values', 'Vector<SecureValue>'),
        ('errors', 'errors', 'Vector<SecureValueError>'),
        ('users', 'users', 'Vector<User>'),
        ('privacy_policy_url', 'privacy_policy_url', 'flags.0?string'),
    )

    def __init__(self, required_types: list, values: list, errors: list, users: list, privacy_policy_url: str = None):
        self.required_types = required_types
        self.values = values
        self.errors = errors
        self.users = users
        self.privacy_policy_url = privacy_policy_url


@register
class SentEmailCode(TLObject):
    """
    TL: account.sentEmailCode  (0x811f854f)
    Type: account.SentEmailCode

    email_pattern: string
    length: int
    """
    CONSTRUCTOR_ID = 0x811f854f
    QUALNAME = 'account.sentEmailCode'
    _PARAMS = (
        ('email_pattern', 'email_pattern', 'string'),
        ('length', 'length', 'int'),
    )

    def __init__(self, email_pattern: str, length: int):
        self.email_pattern = email_pattern
        self.length = length


@register
class Takeout(TLObject):
    """
    TL: account.takeout  (0x4dba4501)
    Type: account.Takeout

    id: long
    """
    CONSTRUCTOR_ID = 0x4dba4501
    QUALNAME = 'account.takeout'
    _PARAMS = (
        ('id', 'id', 'long'),
    )

    def __init__(self, id: int):
        self.id = id


@register
class WallPapersNotModified(TLObject):
    """
    TL: account.wallPapersNotModified  (0x1c199183)
    Type: account.WallPapers
    """
    CONSTRUCTOR_ID = 0x1c199183
    QUALNAME = 'account.wallPapersNotModified'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class WallPapers(TLObject):
    """
    TL: account.wallPapers  (0xcdc3858c)
    Type: account.WallPapers

    hash: long
    wallpapers: Vector<WallPaper>
    """
    CONSTRUCTOR_ID = 0xcdc3858c
    QUALNAME = 'account.wallPapers'
    _PARAMS = (
        ('hash', 'hash', 'long'),
        ('wallpapers', 'wallpapers', 'Vector<WallPaper>'),
    )

    def __init__(self, hash: int, wallpapers: list):
        self.hash = hash
        self.wallpapers = wallpapers


@register
class AutoDownloadSettings(TLObject):
    """
    TL: account.autoDownloadSettings  (0x63cacf26)
    Type: account.AutoDownloadSettings

    low: AutoDownloadSettings
    medium: AutoDownloadSettings
    high: AutoDownloadSettings
    """
    CONSTRUCTOR_ID = 0x63cacf26
    QUALNAME = 'account.autoDownloadSettings'
    _PARAMS = (
        ('low', 'low', 'AutoDownloadSettings'),
        ('medium', 'medium', 'AutoDownloadSettings'),
        ('high', 'high', 'AutoDownloadSettings'),
    )

    def __init__(self, low: 'TLObject', medium: 'TLObject', high: 'TLObject'):
        self.low = low
        self.medium = medium
        self.high = high


@register
class ThemesNotModified(TLObject):
    """
    TL: account.themesNotModified  (0xf41eb622)
    Type: account.Themes
    """
    CONSTRUCTOR_ID = 0xf41eb622
    QUALNAME = 'account.themesNotModified'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class Themes(TLObject):
    """
    TL: account.themes  (0x9a3d8c6d)
    Type: account.Themes

    hash: long
    themes: Vector<Theme>
    """
    CONSTRUCTOR_ID = 0x9a3d8c6d
    QUALNAME = 'account.themes'
    _PARAMS = (
        ('hash', 'hash', 'long'),
        ('themes', 'themes', 'Vector<Theme>'),
    )

    def __init__(self, hash: int, themes: list):
        self.hash = hash
        self.themes = themes


@register
class ContentSettings(TLObject):
    """
    TL: account.contentSettings  (0x57e28221)
    Type: account.ContentSettings

    sensitive_enabled: flags.0?true
    sensitive_can_change: flags.1?true
    """
    CONSTRUCTOR_ID = 0x57e28221
    QUALNAME = 'account.contentSettings'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('sensitive_enabled', 'sensitive_enabled', 'flags.0?true'),
        ('sensitive_can_change', 'sensitive_can_change', 'flags.1?true'),
    )

    def __init__(self, sensitive_enabled: bool = None, sensitive_can_change: bool = None):
        self.sensitive_enabled = sensitive_enabled
        self.sensitive_can_change = sensitive_can_change


@register
class ResetPasswordFailedWait(TLObject):
    """
    TL: account.resetPasswordFailedWait  (0xe3779861)
    Type: account.ResetPasswordResult

    retry_date: int
    """
    CONSTRUCTOR_ID = 0xe3779861
    QUALNAME = 'account.resetPasswordFailedWait'
    _PARAMS = (
        ('retry_date', 'retry_date', 'int'),
    )

    def __init__(self, retry_date: int):
        self.retry_date = retry_date


@register
class ResetPasswordRequestedWait(TLObject):
    """
    TL: account.resetPasswordRequestedWait  (0xe9effc7d)
    Type: account.ResetPasswordResult

    until_date: int
    """
    CONSTRUCTOR_ID = 0xe9effc7d
    QUALNAME = 'account.resetPasswordRequestedWait'
    _PARAMS = (
        ('until_date', 'until_date', 'int'),
    )

    def __init__(self, until_date: int):
        self.until_date = until_date


@register
class ResetPasswordOk(TLObject):
    """
    TL: account.resetPasswordOk  (0xe926d63e)
    Type: account.ResetPasswordResult
    """
    CONSTRUCTOR_ID = 0xe926d63e
    QUALNAME = 'account.resetPasswordOk'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class ChatThemesNotModified(TLObject):
    """
    TL: account.chatThemesNotModified  (0xe011e1c4)
    Type: account.ChatThemes
    """
    CONSTRUCTOR_ID = 0xe011e1c4
    QUALNAME = 'account.chatThemesNotModified'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class ChatThemes(TLObject):
    """
    TL: account.chatThemes  (0xfe4cbebd)
    Type: account.ChatThemes

    hash: int
    themes: Vector<ChatTheme>
    """
    CONSTRUCTOR_ID = 0xfe4cbebd
    QUALNAME = 'account.chatThemes'
    _PARAMS = (
        ('hash', 'hash', 'int'),
        ('themes', 'themes', 'Vector<ChatTheme>'),
    )

    def __init__(self, hash: int, themes: list):
        self.hash = hash
        self.themes = themes


@register
class NoPassword(TLObject):
    """
    TL: account.noPassword  (0x5ea182f6)
    Type: account.Password

    new_salt: bytes
    new_secure_salt: bytes
    secure_random: bytes
    email_unconfirmed_pattern: string
    """
    CONSTRUCTOR_ID = 0x5ea182f6
    QUALNAME = 'account.noPassword'
    _PARAMS = (
        ('new_salt', 'new_salt', 'bytes'),
        ('new_secure_salt', 'new_secure_salt', 'bytes'),
        ('secure_random', 'secure_random', 'bytes'),
        ('email_unconfirmed_pattern', 'email_unconfirmed_pattern', 'string'),
    )

    def __init__(self, new_salt: bytes, new_secure_salt: bytes, secure_random: bytes, email_unconfirmed_pattern: str):
        self.new_salt = new_salt
        self.new_secure_salt = new_secure_salt
        self.secure_random = secure_random
        self.email_unconfirmed_pattern = email_unconfirmed_pattern
