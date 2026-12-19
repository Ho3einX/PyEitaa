"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, TLRequest, register
from ...helpers import generate_random_long


@register
class GetUsersRequest(TLRequest):
    """
    TL: users.getUsers  (0x0d91a548)
    Returns: Vector<User>

    id: Vector<InputUser>
    """
    CONSTRUCTOR_ID = 0x0d91a548
    QUALNAME = 'users.getUsers'
    _PARAMS = (
        ('id', 'id', 'Vector<InputUser>'),
    )
    _RESULT = 'Vector<User>'

    def __init__(self, id: list):
        self.id = id


@register
class GetFullUserRequest(TLRequest):
    """
    TL: users.getFullUser  (0xca30a5b1)
    Returns: UserFull

    id: InputUser
    """
    CONSTRUCTOR_ID = 0xca30a5b1
    QUALNAME = 'users.getFullUser'
    _PARAMS = (
        ('id', 'id', 'InputUser'),
    )
    _RESULT = 'UserFull'

    def __init__(self, id: 'TLObject'):
        self.id = id


@register
class SetSecureValueErrorsRequest(TLRequest):
    """
    TL: users.setSecureValueErrors  (0x90c894b5)
    Returns: Bool

    id: InputUser
    errors: Vector<SecureValueError>
    """
    CONSTRUCTOR_ID = 0x90c894b5
    QUALNAME = 'users.setSecureValueErrors'
    _PARAMS = (
        ('id', 'id', 'InputUser'),
        ('errors', 'errors', 'Vector<SecureValueError>'),
    )
    _RESULT = 'Bool'

    def __init__(self, id: 'TLObject', errors: list):
        self.id = id
        self.errors = errors
