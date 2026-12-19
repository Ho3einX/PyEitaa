"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, TLRequest, register
from ...helpers import generate_random_long


@register
class ReadHistoryRequest(TLRequest):
    """
    TL: channels.readHistory  (0xcc104937)
    Returns: Bool

    channel: InputChannel
    max_id: int
    """
    CONSTRUCTOR_ID = 0xcc104937
    QUALNAME = 'channels.readHistory'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('max_id', 'max_id', 'int'),
    )
    _RESULT = 'Bool'

    def __init__(self, channel: 'TLObject', max_id: int):
        self.channel = channel
        self.max_id = max_id


@register
class DeleteMessagesRequest(TLRequest):
    """
    TL: channels.deleteMessages  (0x84c1fd4e)
    Returns: messages.AffectedMessages

    channel: InputChannel
    id: Vector<int>
    """
    CONSTRUCTOR_ID = 0x84c1fd4e
    QUALNAME = 'channels.deleteMessages'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('id', 'id', 'Vector<int>'),
    )
    _RESULT = 'messages.AffectedMessages'

    def __init__(self, channel: 'TLObject', id: list):
        self.channel = channel
        self.id = id


@register
class DeleteUserHistoryRequest(TLRequest):
    """
    TL: channels.deleteUserHistory  (0xd10dd71b)
    Returns: messages.AffectedHistory

    channel: InputChannel
    user_id: InputUser
    """
    CONSTRUCTOR_ID = 0xd10dd71b
    QUALNAME = 'channels.deleteUserHistory'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('user_id', 'user_id', 'InputUser'),
    )
    _RESULT = 'messages.AffectedHistory'

    def __init__(self, channel: 'TLObject', user_id: 'TLObject'):
        self.channel = channel
        self.user_id = user_id


@register
class ReportSpamRequest(TLRequest):
    """
    TL: channels.reportSpam  (0xfe087810)
    Returns: Bool

    channel: InputChannel
    user_id: InputUser
    id: Vector<int>
    """
    CONSTRUCTOR_ID = 0xfe087810
    QUALNAME = 'channels.reportSpam'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('user_id', 'user_id', 'InputUser'),
        ('id', 'id', 'Vector<int>'),
    )
    _RESULT = 'Bool'

    def __init__(self, channel: 'TLObject', user_id: 'TLObject', id: list):
        self.channel = channel
        self.user_id = user_id
        self.id = id


@register
class GetMessagesRequest(TLRequest):
    """
    TL: channels.getMessages  (0xad8c9a23)
    Returns: messages.Messages

    channel: InputChannel
    id: Vector<InputMessage>
    """
    CONSTRUCTOR_ID = 0xad8c9a23
    QUALNAME = 'channels.getMessages'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('id', 'id', 'Vector<InputMessage>'),
    )
    _RESULT = 'messages.Messages'

    def __init__(self, channel: 'TLObject', id: list):
        self.channel = channel
        self.id = id


@register
class GetParticipantsRequest(TLRequest):
    """
    TL: channels.getParticipants  (0x77ced9d0)
    Returns: channels.ChannelParticipants

    channel: InputChannel
    filter: ChannelParticipantsFilter
    offset: int
    limit: int
    hash: long
    """
    CONSTRUCTOR_ID = 0x77ced9d0
    QUALNAME = 'channels.getParticipants'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('filter', 'filter', 'ChannelParticipantsFilter'),
        ('offset', 'offset', 'int'),
        ('limit', 'limit', 'int'),
        ('hash', 'hash', 'long'),
    )
    _RESULT = 'channels.ChannelParticipants'

    def __init__(self, channel: 'TLObject', filter: 'TLObject', offset: int, limit: int, hash: int):
        self.channel = channel
        self.filter = filter
        self.offset = offset
        self.limit = limit
        self.hash = hash


@register
class GetParticipantRequest(TLRequest):
    """
    TL: channels.getParticipant  (0xa0ab6cc6)
    Returns: channels.ChannelParticipant

    channel: InputChannel
    participant: InputPeer
    """
    CONSTRUCTOR_ID = 0xa0ab6cc6
    QUALNAME = 'channels.getParticipant'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('participant', 'participant', 'InputPeer'),
    )
    _RESULT = 'channels.ChannelParticipant'

    def __init__(self, channel: 'TLObject', participant: 'TLObject'):
        self.channel = channel
        self.participant = participant


@register
class GetChannelsRequest(TLRequest):
    """
    TL: channels.getChannels  (0x0a7f6bbb)
    Returns: messages.Chats

    id: Vector<InputChannel>
    """
    CONSTRUCTOR_ID = 0x0a7f6bbb
    QUALNAME = 'channels.getChannels'
    _PARAMS = (
        ('id', 'id', 'Vector<InputChannel>'),
    )
    _RESULT = 'messages.Chats'

    def __init__(self, id: list):
        self.id = id


@register
class GetFullChannelRequest(TLRequest):
    """
    TL: channels.getFullChannel  (0x08736a09)
    Returns: messages.ChatFull

    channel: InputChannel
    """
    CONSTRUCTOR_ID = 0x08736a09
    QUALNAME = 'channels.getFullChannel'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
    )
    _RESULT = 'messages.ChatFull'

    def __init__(self, channel: 'TLObject'):
        self.channel = channel


@register
class CreateChannelRequest(TLRequest):
    """
    TL: channels.createChannel  (0x3d5fb10f)
    Returns: Updates

    broadcast: flags.0?true
    megagroup: flags.1?true
    for_import: flags.3?true
    title: string
    about: string
    geo_point: flags.2?InputGeoPoint
    address: flags.2?string
    """
    CONSTRUCTOR_ID = 0x3d5fb10f
    QUALNAME = 'channels.createChannel'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('broadcast', 'broadcast', 'flags.0?true'),
        ('megagroup', 'megagroup', 'flags.1?true'),
        ('for_import', 'for_import', 'flags.3?true'),
        ('title', 'title', 'string'),
        ('about', 'about', 'string'),
        ('geo_point', 'geo_point', 'flags.2?InputGeoPoint'),
        ('address', 'address', 'flags.2?string'),
    )
    _RESULT = 'Updates'

    def __init__(self, title: str, about: str, broadcast: bool = None, megagroup: bool = None, for_import: bool = None, geo_point: 'TLObject' = None, address: str = None):
        self.broadcast = broadcast
        self.megagroup = megagroup
        self.for_import = for_import
        self.title = title
        self.about = about
        self.geo_point = geo_point
        self.address = address


@register
class EditAdminRequest(TLRequest):
    """
    TL: channels.editAdmin  (0xd33c8902)
    Returns: Updates

    channel: InputChannel
    user_id: InputUser
    admin_rights: ChatAdminRights
    rank: string
    """
    CONSTRUCTOR_ID = 0xd33c8902
    QUALNAME = 'channels.editAdmin'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('user_id', 'user_id', 'InputUser'),
        ('admin_rights', 'admin_rights', 'ChatAdminRights'),
        ('rank', 'rank', 'string'),
    )
    _RESULT = 'Updates'

    def __init__(self, channel: 'TLObject', user_id: 'TLObject', admin_rights: 'TLObject', rank: str):
        self.channel = channel
        self.user_id = user_id
        self.admin_rights = admin_rights
        self.rank = rank


@register
class EditTitleRequest(TLRequest):
    """
    TL: channels.editTitle  (0x566decd0)
    Returns: Updates

    channel: InputChannel
    title: string
    """
    CONSTRUCTOR_ID = 0x566decd0
    QUALNAME = 'channels.editTitle'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('title', 'title', 'string'),
    )
    _RESULT = 'Updates'

    def __init__(self, channel: 'TLObject', title: str):
        self.channel = channel
        self.title = title


@register
class EditPhotoRequest(TLRequest):
    """
    TL: channels.editPhoto  (0xf12e57c9)
    Returns: Updates

    channel: InputChannel
    photo: InputChatPhoto
    """
    CONSTRUCTOR_ID = 0xf12e57c9
    QUALNAME = 'channels.editPhoto'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('photo', 'photo', 'InputChatPhoto'),
    )
    _RESULT = 'Updates'

    def __init__(self, channel: 'TLObject', photo: 'TLObject'):
        self.channel = channel
        self.photo = photo


@register
class CheckUsernameRequest(TLRequest):
    """
    TL: channels.checkUsername  (0x10e6bd2c)
    Returns: Bool

    channel: InputChannel
    username: string
    """
    CONSTRUCTOR_ID = 0x10e6bd2c
    QUALNAME = 'channels.checkUsername'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('username', 'username', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, channel: 'TLObject', username: str):
        self.channel = channel
        self.username = username


@register
class UpdateUsernameRequest(TLRequest):
    """
    TL: channels.updateUsername  (0x3514b3de)
    Returns: Bool

    channel: InputChannel
    username: string
    """
    CONSTRUCTOR_ID = 0x3514b3de
    QUALNAME = 'channels.updateUsername'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('username', 'username', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, channel: 'TLObject', username: str):
        self.channel = channel
        self.username = username


@register
class JoinChannelRequest(TLRequest):
    """
    TL: channels.joinChannel  (0x24b524c5)
    Returns: Updates

    channel: InputChannel
    """
    CONSTRUCTOR_ID = 0x24b524c5
    QUALNAME = 'channels.joinChannel'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
    )
    _RESULT = 'Updates'

    def __init__(self, channel: 'TLObject'):
        self.channel = channel


@register
class LeaveChannelRequest(TLRequest):
    """
    TL: channels.leaveChannel  (0xf836aa95)
    Returns: Updates

    channel: InputChannel
    """
    CONSTRUCTOR_ID = 0xf836aa95
    QUALNAME = 'channels.leaveChannel'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
    )
    _RESULT = 'Updates'

    def __init__(self, channel: 'TLObject'):
        self.channel = channel


@register
class InviteToChannelRequest(TLRequest):
    """
    TL: channels.inviteToChannel  (0x199f3a6c)
    Returns: Updates

    channel: InputChannel
    users: Vector<InputUser>
    """
    CONSTRUCTOR_ID = 0x199f3a6c
    QUALNAME = 'channels.inviteToChannel'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('users', 'users', 'Vector<InputUser>'),
    )
    _RESULT = 'Updates'

    def __init__(self, channel: 'TLObject', users: list):
        self.channel = channel
        self.users = users


@register
class InviteToChannelLayer84Request(TLRequest):
    """
    TL: channels.inviteToChannelLayer84  (0xc7560885)
    Returns: Updates

    channel: InputChannel
    """
    CONSTRUCTOR_ID = 0xc7560885
    QUALNAME = 'channels.inviteToChannelLayer84'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
    )
    _RESULT = 'Updates'

    def __init__(self, channel: 'TLObject'):
        self.channel = channel


@register
class DeleteChannelRequest(TLRequest):
    """
    TL: channels.deleteChannel  (0xc0111fe3)
    Returns: Updates

    channel: InputChannel
    """
    CONSTRUCTOR_ID = 0xc0111fe3
    QUALNAME = 'channels.deleteChannel'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
    )
    _RESULT = 'Updates'

    def __init__(self, channel: 'TLObject'):
        self.channel = channel


@register
class ExportMessageLinkRequest(TLRequest):
    """
    TL: channels.exportMessageLink  (0xe63fadeb)
    Returns: ExportedMessageLink

    grouped: flags.0?true
    thread: flags.1?true
    channel: InputChannel
    id: int
    """
    CONSTRUCTOR_ID = 0xe63fadeb
    QUALNAME = 'channels.exportMessageLink'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('grouped', 'grouped', 'flags.0?true'),
        ('thread', 'thread', 'flags.1?true'),
        ('channel', 'channel', 'InputChannel'),
        ('id', 'id', 'int'),
    )
    _RESULT = 'ExportedMessageLink'

    def __init__(self, channel: 'TLObject', id: int, grouped: bool = None, thread: bool = None):
        self.grouped = grouped
        self.thread = thread
        self.channel = channel
        self.id = id


@register
class ToggleSignaturesRequest(TLRequest):
    """
    TL: channels.toggleSignatures  (0x1f69b606)
    Returns: Updates

    channel: InputChannel
    enabled: Bool
    """
    CONSTRUCTOR_ID = 0x1f69b606
    QUALNAME = 'channels.toggleSignatures'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('enabled', 'enabled', 'Bool'),
    )
    _RESULT = 'Updates'

    def __init__(self, channel: 'TLObject', enabled: bool):
        self.channel = channel
        self.enabled = enabled


@register
class GetAdminedPublicChannelsRequest(TLRequest):
    """
    TL: channels.getAdminedPublicChannels  (0xf8b036af)
    Returns: messages.Chats

    by_location: flags.0?true
    check_limit: flags.1?true
    """
    CONSTRUCTOR_ID = 0xf8b036af
    QUALNAME = 'channels.getAdminedPublicChannels'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('by_location', 'by_location', 'flags.0?true'),
        ('check_limit', 'check_limit', 'flags.1?true'),
    )
    _RESULT = 'messages.Chats'

    def __init__(self, by_location: bool = None, check_limit: bool = None):
        self.by_location = by_location
        self.check_limit = check_limit


@register
class EditBannedRequest(TLRequest):
    """
    TL: channels.editBanned  (0x96e6cd81)
    Returns: Updates

    channel: InputChannel
    participant: InputPeer
    banned_rights: ChatBannedRights
    """
    CONSTRUCTOR_ID = 0x96e6cd81
    QUALNAME = 'channels.editBanned'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('participant', 'participant', 'InputPeer'),
        ('banned_rights', 'banned_rights', 'ChatBannedRights'),
    )
    _RESULT = 'Updates'

    def __init__(self, channel: 'TLObject', participant: 'TLObject', banned_rights: 'TLObject'):
        self.channel = channel
        self.participant = participant
        self.banned_rights = banned_rights


@register
class GetAdminLogRequest(TLRequest):
    """
    TL: channels.getAdminLog  (0x33ddf480)
    Returns: channels.AdminLogResults

    channel: InputChannel
    q: string
    events_filter: flags.0?ChannelAdminLogEventsFilter
    admins: flags.1?Vector<InputUser>
    max_id: long
    min_id: long
    limit: int
    """
    CONSTRUCTOR_ID = 0x33ddf480
    QUALNAME = 'channels.getAdminLog'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('channel', 'channel', 'InputChannel'),
        ('q', 'q', 'string'),
        ('events_filter', 'events_filter', 'flags.0?ChannelAdminLogEventsFilter'),
        ('admins', 'admins', 'flags.1?Vector<InputUser>'),
        ('max_id', 'max_id', 'long'),
        ('min_id', 'min_id', 'long'),
        ('limit', 'limit', 'int'),
    )
    _RESULT = 'channels.AdminLogResults'

    def __init__(self, channel: 'TLObject', q: str, max_id: int, min_id: int, limit: int, events_filter: 'TLObject' = None, admins: list = None):
        self.channel = channel
        self.q = q
        self.events_filter = events_filter
        self.admins = admins
        self.max_id = max_id
        self.min_id = min_id
        self.limit = limit


@register
class SetStickersRequest(TLRequest):
    """
    TL: channels.setStickers  (0xea8ca4f9)
    Returns: Bool

    channel: InputChannel
    stickerset: InputStickerSet
    """
    CONSTRUCTOR_ID = 0xea8ca4f9
    QUALNAME = 'channels.setStickers'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('stickerset', 'stickerset', 'InputStickerSet'),
    )
    _RESULT = 'Bool'

    def __init__(self, channel: 'TLObject', stickerset: 'TLObject'):
        self.channel = channel
        self.stickerset = stickerset


@register
class ReadMessageContentsRequest(TLRequest):
    """
    TL: channels.readMessageContents  (0xeab5dc38)
    Returns: Bool

    channel: InputChannel
    id: Vector<int>
    """
    CONSTRUCTOR_ID = 0xeab5dc38
    QUALNAME = 'channels.readMessageContents'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('id', 'id', 'Vector<int>'),
    )
    _RESULT = 'Bool'

    def __init__(self, channel: 'TLObject', id: list):
        self.channel = channel
        self.id = id


@register
class DeleteHistoryRequest(TLRequest):
    """
    TL: channels.deleteHistory  (0xaf369d42)
    Returns: Bool

    channel: InputChannel
    max_id: int
    """
    CONSTRUCTOR_ID = 0xaf369d42
    QUALNAME = 'channels.deleteHistory'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('max_id', 'max_id', 'int'),
    )
    _RESULT = 'Bool'

    def __init__(self, channel: 'TLObject', max_id: int):
        self.channel = channel
        self.max_id = max_id


@register
class TogglePreHistoryHiddenRequest(TLRequest):
    """
    TL: channels.togglePreHistoryHidden  (0xeabbb94c)
    Returns: Updates

    channel: InputChannel
    enabled: Bool
    """
    CONSTRUCTOR_ID = 0xeabbb94c
    QUALNAME = 'channels.togglePreHistoryHidden'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('enabled', 'enabled', 'Bool'),
    )
    _RESULT = 'Updates'

    def __init__(self, channel: 'TLObject', enabled: bool):
        self.channel = channel
        self.enabled = enabled


@register
class GetLeftChannelsRequest(TLRequest):
    """
    TL: channels.getLeftChannels  (0x8341ecc0)
    Returns: messages.Chats

    offset: int
    """
    CONSTRUCTOR_ID = 0x8341ecc0
    QUALNAME = 'channels.getLeftChannels'
    _PARAMS = (
        ('offset', 'offset', 'int'),
    )
    _RESULT = 'messages.Chats'

    def __init__(self, offset: int):
        self.offset = offset


@register
class GetGroupsForDiscussionRequest(TLRequest):
    """
    TL: channels.getGroupsForDiscussion  (0xf5dad378)
    Returns: messages.Chats
    """
    CONSTRUCTOR_ID = 0xf5dad378
    QUALNAME = 'channels.getGroupsForDiscussion'
    _PARAMS = (
    )
    _RESULT = 'messages.Chats'

    def __init__(self):
        pass


@register
class SetDiscussionGroupRequest(TLRequest):
    """
    TL: channels.setDiscussionGroup  (0x40582bb2)
    Returns: Bool

    broadcast: InputChannel
    group: InputChannel
    """
    CONSTRUCTOR_ID = 0x40582bb2
    QUALNAME = 'channels.setDiscussionGroup'
    _PARAMS = (
        ('broadcast', 'broadcast', 'InputChannel'),
        ('group', 'group', 'InputChannel'),
    )
    _RESULT = 'Bool'

    def __init__(self, broadcast: 'TLObject', group: 'TLObject'):
        self.broadcast = broadcast
        self.group = group


@register
class EditCreatorRequest(TLRequest):
    """
    TL: channels.editCreator  (0x8f38cd1f)
    Returns: Updates

    channel: InputChannel
    user_id: InputUser
    password: InputCheckPasswordSRP
    """
    CONSTRUCTOR_ID = 0x8f38cd1f
    QUALNAME = 'channels.editCreator'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('user_id', 'user_id', 'InputUser'),
        ('password', 'password', 'InputCheckPasswordSRP'),
    )
    _RESULT = 'Updates'

    def __init__(self, channel: 'TLObject', user_id: 'TLObject', password: 'TLObject'):
        self.channel = channel
        self.user_id = user_id
        self.password = password


@register
class EditLocationRequest(TLRequest):
    """
    TL: channels.editLocation  (0x58e63f6d)
    Returns: Bool

    channel: InputChannel
    geo_point: InputGeoPoint
    address: string
    """
    CONSTRUCTOR_ID = 0x58e63f6d
    QUALNAME = 'channels.editLocation'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('geo_point', 'geo_point', 'InputGeoPoint'),
        ('address', 'address', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, channel: 'TLObject', geo_point: 'TLObject', address: str):
        self.channel = channel
        self.geo_point = geo_point
        self.address = address


@register
class ToggleSlowModeRequest(TLRequest):
    """
    TL: channels.toggleSlowMode  (0xedd49ef0)
    Returns: Updates

    channel: InputChannel
    seconds: int
    """
    CONSTRUCTOR_ID = 0xedd49ef0
    QUALNAME = 'channels.toggleSlowMode'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('seconds', 'seconds', 'int'),
    )
    _RESULT = 'Updates'

    def __init__(self, channel: 'TLObject', seconds: int):
        self.channel = channel
        self.seconds = seconds


@register
class GetInactiveChannelsRequest(TLRequest):
    """
    TL: channels.getInactiveChannels  (0x11e831ee)
    Returns: messages.InactiveChats
    """
    CONSTRUCTOR_ID = 0x11e831ee
    QUALNAME = 'channels.getInactiveChannels'
    _PARAMS = (
    )
    _RESULT = 'messages.InactiveChats'

    def __init__(self):
        pass


@register
class ConvertToGigagroupRequest(TLRequest):
    """
    TL: channels.convertToGigagroup  (0x0b290c69)
    Returns: Updates

    channel: InputChannel
    """
    CONSTRUCTOR_ID = 0x0b290c69
    QUALNAME = 'channels.convertToGigagroup'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
    )
    _RESULT = 'Updates'

    def __init__(self, channel: 'TLObject'):
        self.channel = channel


@register
class ViewSponsoredMessageRequest(TLRequest):
    """
    TL: channels.viewSponsoredMessage  (0xbeaedb94)
    Returns: Bool

    channel: InputChannel
    random_id: bytes
    """
    CONSTRUCTOR_ID = 0xbeaedb94
    QUALNAME = 'channels.viewSponsoredMessage'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('random_id', 'random_id', 'bytes'),
    )
    _RESULT = 'Bool'

    def __init__(self, channel: 'TLObject', random_id: bytes = None):
        self.channel = channel
        self.random_id = random_id


@register
class GetSponsoredMessagesRequest(TLRequest):
    """
    TL: channels.getSponsoredMessages  (0xec210fbf)
    Returns: messages.SponsoredMessages

    channel: InputChannel
    """
    CONSTRUCTOR_ID = 0xec210fbf
    QUALNAME = 'channels.getSponsoredMessages'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
    )
    _RESULT = 'messages.SponsoredMessages'

    def __init__(self, channel: 'TLObject'):
        self.channel = channel
