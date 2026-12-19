"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, register


@register
class SentCode(TLObject):
    """
    TL: auth.sentCode  (0x5e002502)
    Type: auth.SentCode

    type: auth.SentCodeType
    phone_code_hash: string
    next_type: flags.1?auth.CodeType
    timeout: flags.2?int
    """
    CONSTRUCTOR_ID = 0x5e002502
    QUALNAME = 'auth.sentCode'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('type', 'type', 'auth.SentCodeType'),
        ('phone_code_hash', 'phone_code_hash', 'string'),
        ('next_type', 'next_type', 'flags.1?auth.CodeType'),
        ('timeout', 'timeout', 'flags.2?int'),
    )

    def __init__(self, type: 'TLObject', phone_code_hash: str, next_type: 'TLObject' = None, timeout: int = None):
        self.type = type
        self.phone_code_hash = phone_code_hash
        self.next_type = next_type
        self.timeout = timeout


@register
class Authorization(TLObject):
    """
    TL: auth.authorization  (0xcd050916)
    Type: auth.Authorization

    token: string
    user: User
    """
    CONSTRUCTOR_ID = 0xcd050916
    QUALNAME = 'auth.authorization'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('token', 'token', 'string'),
        ('user', 'user', 'User'),
    )

    def __init__(self, token: str, user: 'TLObject'):
        self.token = token
        self.user = user


@register
class AuthorizationSignUpRequired(TLObject):
    """
    TL: auth.authorizationSignUpRequired  (0x44747e9a)
    Type: auth.Authorization

    terms_of_service: flags.0?help.TermsOfService
    """
    CONSTRUCTOR_ID = 0x44747e9a
    QUALNAME = 'auth.authorizationSignUpRequired'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('terms_of_service', 'terms_of_service', 'flags.0?help.TermsOfService'),
    )

    def __init__(self, terms_of_service: 'TLObject' = None):
        self.terms_of_service = terms_of_service


@register
class ExportedAuthorization(TLObject):
    """
    TL: auth.exportedAuthorization  (0xb434e2b8)
    Type: auth.ExportedAuthorization

    id: long
    bytes: bytes
    """
    CONSTRUCTOR_ID = 0xb434e2b8
    QUALNAME = 'auth.exportedAuthorization'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('bytes', 'bytes', 'bytes'),
    )

    def __init__(self, id: int, bytes: bytes):
        self.id = id
        self.bytes = bytes


@register
class PasswordRecovery(TLObject):
    """
    TL: auth.passwordRecovery  (0x137948a5)
    Type: auth.PasswordRecovery

    email_pattern: string
    """
    CONSTRUCTOR_ID = 0x137948a5
    QUALNAME = 'auth.passwordRecovery'
    _PARAMS = (
        ('email_pattern', 'email_pattern', 'string'),
    )

    def __init__(self, email_pattern: str):
        self.email_pattern = email_pattern


@register
class CodeTypeSms(TLObject):
    """
    TL: auth.codeTypeSms  (0x72a3158c)
    Type: auth.CodeType
    """
    CONSTRUCTOR_ID = 0x72a3158c
    QUALNAME = 'auth.codeTypeSms'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class CodeTypeCall(TLObject):
    """
    TL: auth.codeTypeCall  (0x741cd3e3)
    Type: auth.CodeType
    """
    CONSTRUCTOR_ID = 0x741cd3e3
    QUALNAME = 'auth.codeTypeCall'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class CodeTypeFlashCall(TLObject):
    """
    TL: auth.codeTypeFlashCall  (0x226ccefb)
    Type: auth.CodeType
    """
    CONSTRUCTOR_ID = 0x226ccefb
    QUALNAME = 'auth.codeTypeFlashCall'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SentCodeTypeApp(TLObject):
    """
    TL: auth.sentCodeTypeApp  (0x3dbb5986)
    Type: auth.SentCodeType

    length: int
    """
    CONSTRUCTOR_ID = 0x3dbb5986
    QUALNAME = 'auth.sentCodeTypeApp'
    _PARAMS = (
        ('length', 'length', 'int'),
    )

    def __init__(self, length: int):
        self.length = length


@register
class SentCodeTypeSms(TLObject):
    """
    TL: auth.sentCodeTypeSms  (0xc000bba2)
    Type: auth.SentCodeType

    length: int
    """
    CONSTRUCTOR_ID = 0xc000bba2
    QUALNAME = 'auth.sentCodeTypeSms'
    _PARAMS = (
        ('length', 'length', 'int'),
    )

    def __init__(self, length: int):
        self.length = length


@register
class SentCodeTypeCall(TLObject):
    """
    TL: auth.sentCodeTypeCall  (0x5353e5a7)
    Type: auth.SentCodeType

    length: int
    """
    CONSTRUCTOR_ID = 0x5353e5a7
    QUALNAME = 'auth.sentCodeTypeCall'
    _PARAMS = (
        ('length', 'length', 'int'),
    )

    def __init__(self, length: int):
        self.length = length


@register
class SentCodeTypeFlashCall(TLObject):
    """
    TL: auth.sentCodeTypeFlashCall  (0xab03c6d9)
    Type: auth.SentCodeType

    pattern: string
    """
    CONSTRUCTOR_ID = 0xab03c6d9
    QUALNAME = 'auth.sentCodeTypeFlashCall'
    _PARAMS = (
        ('pattern', 'pattern', 'string'),
    )

    def __init__(self, pattern: str):
        self.pattern = pattern


@register
class LoginToken(TLObject):
    """
    TL: auth.loginToken  (0x629f1980)
    Type: auth.LoginToken

    expires: int
    token: bytes
    """
    CONSTRUCTOR_ID = 0x629f1980
    QUALNAME = 'auth.loginToken'
    _PARAMS = (
        ('expires', 'expires', 'int'),
        ('token', 'token', 'bytes'),
    )

    def __init__(self, expires: int, token: bytes):
        self.expires = expires
        self.token = token


@register
class LoginTokenMigrateTo(TLObject):
    """
    TL: auth.loginTokenMigrateTo  (0x068e9916)
    Type: auth.LoginToken

    dc_id: int
    token: bytes
    """
    CONSTRUCTOR_ID = 0x068e9916
    QUALNAME = 'auth.loginTokenMigrateTo'
    _PARAMS = (
        ('dc_id', 'dc_id', 'int'),
        ('token', 'token', 'bytes'),
    )

    def __init__(self, dc_id: int, token: bytes):
        self.dc_id = dc_id
        self.token = token


@register
class LoginTokenSuccess(TLObject):
    """
    TL: auth.loginTokenSuccess  (0x390d5c5e)
    Type: auth.LoginToken

    authorization: auth.Authorization
    """
    CONSTRUCTOR_ID = 0x390d5c5e
    QUALNAME = 'auth.loginTokenSuccess'
    _PARAMS = (
        ('authorization', 'authorization', 'auth.Authorization'),
    )

    def __init__(self, authorization: 'TLObject'):
        self.authorization = authorization
