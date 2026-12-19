"""Specific server errors, mapped from their text."""
import re

from .rpcbaseerrors import (
    RPCError, BadRequestError, UnauthorizedError, ForbiddenError, NotFoundError, FloodError, InvalidDCError,
)


class InvalidLoginError(UnauthorizedError):
    """The token is missing, expired or invalid"""
    message = 'INVALID_LOGIN'


class SessionPasswordNeededError(UnauthorizedError):
    """Two step verification is enabled and a password is required"""
    message = 'SESSION_PASSWORD_NEEDED'


class AuthKeyUnregisteredError(UnauthorizedError):
    """The session is not authorized"""
    message = 'AUTH_KEY_UNREGISTERED'


class SessionRevokedError(UnauthorizedError):
    """The session was terminated"""
    message = 'SESSION_REVOKED'


class UserDeactivatedError(UnauthorizedError):
    """The account was deleted"""
    message = 'USER_DEACTIVATED'


class PhoneNumberInvalidError(BadRequestError):
    """The phone number is invalid"""
    message = 'PHONE_NUMBER_INVALID'


class PhoneNumberBannedError(BadRequestError):
    """The phone number is banned"""
    message = 'PHONE_NUMBER_BANNED'


class PhoneNumberUnoccupiedError(BadRequestError):
    """The phone number is not yet registered"""
    message = 'PHONE_NUMBER_UNOCCUPIED'


class PhoneCodeInvalidError(BadRequestError):
    """The code is invalid"""
    message = 'PHONE_CODE_INVALID'


class PhoneCodeExpiredError(BadRequestError):
    """The code has expired"""
    message = 'PHONE_CODE_EXPIRED'


class PhoneCodeEmptyError(BadRequestError):
    """The code is missing"""
    message = 'PHONE_CODE_EMPTY'


class PhoneCodeHashEmptyError(BadRequestError):
    """The phone code hash is missing"""
    message = 'PHONE_CODE_HASH_EMPTY'


class PasswordHashInvalidError(BadRequestError):
    """The two step verification password is wrong"""
    message = 'PASSWORD_HASH_INVALID'


class SrpIdInvalidError(BadRequestError):
    """The SRP id is invalid, request the password again"""
    message = 'SRP_ID_INVALID'


class FirstnameInvalidError(BadRequestError):
    """The first name is invalid"""
    message = 'FIRSTNAME_INVALID'


class PeerIdInvalidError(BadRequestError):
    """The peer id is invalid or unknown"""
    message = 'PEER_ID_INVALID'


class UsernameInvalidError(BadRequestError):
    """The username is invalid"""
    message = 'USERNAME_INVALID'


class UsernameNotOccupiedError(BadRequestError):
    """No user or channel has this username"""
    message = 'USERNAME_NOT_OCCUPIED'


class UsernameOccupiedError(BadRequestError):
    """The username is already taken"""
    message = 'USERNAME_OCCUPIED'


class MessageEmptyError(BadRequestError):
    """The message is empty"""
    message = 'MESSAGE_EMPTY'


class MessageTooLongError(BadRequestError):
    """The message is too long"""
    message = 'MESSAGE_TOO_LONG'


class MessageIdInvalidError(BadRequestError):
    """The message id is invalid"""
    message = 'MESSAGE_ID_INVALID'


class MessageNotModifiedError(BadRequestError):
    """The new content is the same as the old one"""
    message = 'MESSAGE_NOT_MODIFIED'


class ChannelInvalidError(BadRequestError):
    """The channel is invalid"""
    message = 'CHANNEL_INVALID'


class ChannelPrivateError(BadRequestError):
    """The channel is private or you were banned"""
    message = 'CHANNEL_PRIVATE'


class ChatIdInvalidError(BadRequestError):
    """The chat id is invalid"""
    message = 'CHAT_ID_INVALID'


class ChatAdminRequiredError(BadRequestError):
    """Admin rights are required"""
    message = 'CHAT_ADMIN_REQUIRED'


class UserIdInvalidError(BadRequestError):
    """The user id is invalid"""
    message = 'USER_ID_INVALID'


class FilePartsInvalidError(BadRequestError):
    """The number of file parts is invalid"""
    message = 'FILE_PARTS_INVALID'


class FileReferenceExpiredError(BadRequestError):
    """The file reference expired, fetch the message again"""
    message = 'FILE_REFERENCE_EXPIRED'


class MediaEmptyError(BadRequestError):
    """The media is invalid"""
    message = 'MEDIA_EMPTY'


class InvalidConstructorError(NotFoundError):
    """The server does not support this method"""
    message = 'INVALID_CONSTRUCTOR'


class ChatWriteForbiddenError(ForbiddenError):
    """You cannot write in this chat"""
    message = 'CHAT_WRITE_FORBIDDEN'


class UserIsBlockedError(BadRequestError):
    """The user blocked you"""
    message = 'USER_IS_BLOCKED'


class UserPrivacyRestrictedError(ForbiddenError):
    """The user privacy settings forbid this"""
    message = 'USER_PRIVACY_RESTRICTED'



class FloodWaitError(FloodError):
    """Too many requests; wait `seconds` before trying again"""

    def __init__(self, request=None, message=None, code=None, capture=0):
        self.seconds = int(capture)
        super().__init__(request, "FLOOD_WAIT_%d" % self.seconds, 420)


class SlowModeWaitError(FloodError):
    """Slow mode is enabled in this chat; wait `seconds`"""

    def __init__(self, request=None, message=None, code=None, capture=0):
        self.seconds = int(capture)
        super().__init__(request, "SLOWMODE_WAIT_%d" % self.seconds, 420)


class PhoneMigrateError(InvalidDCError):
    def __init__(self, request=None, message=None, code=None, capture=0):
        self.new_dc = int(capture)
        super().__init__(request, "PHONE_MIGRATE_%d" % self.new_dc, 303)


class FileMigrateError(InvalidDCError):
    def __init__(self, request=None, message=None, code=None, capture=0):
        self.new_dc = int(capture)
        super().__init__(request, "FILE_MIGRATE_%d" % self.new_dc, 303)


rpc_errors_dict = {

    'INVALID_LOGIN': InvalidLoginError,
    'SESSION_PASSWORD_NEEDED': SessionPasswordNeededError,
    'AUTH_KEY_UNREGISTERED': AuthKeyUnregisteredError,
    'SESSION_REVOKED': SessionRevokedError,
    'USER_DEACTIVATED': UserDeactivatedError,
    'PHONE_NUMBER_INVALID': PhoneNumberInvalidError,
    'PHONE_NUMBER_BANNED': PhoneNumberBannedError,
    'PHONE_NUMBER_UNOCCUPIED': PhoneNumberUnoccupiedError,
    'PHONE_CODE_INVALID': PhoneCodeInvalidError,
    'PHONE_CODE_EXPIRED': PhoneCodeExpiredError,
    'PHONE_CODE_EMPTY': PhoneCodeEmptyError,
    'PHONE_CODE_HASH_EMPTY': PhoneCodeHashEmptyError,
    'PASSWORD_HASH_INVALID': PasswordHashInvalidError,
    'SRP_ID_INVALID': SrpIdInvalidError,
    'FIRSTNAME_INVALID': FirstnameInvalidError,
    'PEER_ID_INVALID': PeerIdInvalidError,
    'USERNAME_INVALID': UsernameInvalidError,
    'USERNAME_NOT_OCCUPIED': UsernameNotOccupiedError,
    'USERNAME_OCCUPIED': UsernameOccupiedError,
    'MESSAGE_EMPTY': MessageEmptyError,
    'MESSAGE_TOO_LONG': MessageTooLongError,
    'MESSAGE_ID_INVALID': MessageIdInvalidError,
    'MESSAGE_NOT_MODIFIED': MessageNotModifiedError,
    'CHANNEL_INVALID': ChannelInvalidError,
    'CHANNEL_PRIVATE': ChannelPrivateError,
    'CHAT_ID_INVALID': ChatIdInvalidError,
    'CHAT_ADMIN_REQUIRED': ChatAdminRequiredError,
    'USER_ID_INVALID': UserIdInvalidError,
    'FILE_PARTS_INVALID': FilePartsInvalidError,
    'FILE_REFERENCE_EXPIRED': FileReferenceExpiredError,
    'MEDIA_EMPTY': MediaEmptyError,
    'INVALID_CONSTRUCTOR': InvalidConstructorError,
    'CHAT_WRITE_FORBIDDEN': ChatWriteForbiddenError,
    'USER_IS_BLOCKED': UserIsBlockedError,
    'USER_PRIVACY_RESTRICTED': UserPrivacyRestrictedError,
}

rpc_errors_re = (
    (re.compile(r"^FLOOD_WAIT_(\d+)$"), FloodWaitError),
    (re.compile(r"^SLOWMODE_WAIT_(\d+)$"), SlowModeWaitError),
    (re.compile(r"^PHONE_MIGRATE_(\d+)$"), PhoneMigrateError),
    (re.compile(r"^FILE_MIGRATE_(\d+)$"), FileMigrateError),
)
