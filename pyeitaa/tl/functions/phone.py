"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, TLRequest, register
from ...helpers import generate_random_long


@register
class GetCallConfigRequest(TLRequest):
    """
    TL: phone.getCallConfig  (0x55451fa9)
    Returns: DataJSON
    """
    CONSTRUCTOR_ID = 0x55451fa9
    QUALNAME = 'phone.getCallConfig'
    _PARAMS = (
    )
    _RESULT = 'DataJSON'

    def __init__(self):
        pass


@register
class RequestCallRequest(TLRequest):
    """
    TL: phone.requestCall  (0x42ff96ed)
    Returns: phone.PhoneCall

    video: flags.0?true
    user_id: InputUser
    random_id: int
    g_a_hash: bytes
    protocol: PhoneCallProtocol
    """
    CONSTRUCTOR_ID = 0x42ff96ed
    QUALNAME = 'phone.requestCall'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('video', 'video', 'flags.0?true'),
        ('user_id', 'user_id', 'InputUser'),
        ('random_id', 'random_id', 'int'),
        ('g_a_hash', 'g_a_hash', 'bytes'),
        ('protocol', 'protocol', 'PhoneCallProtocol'),
    )
    _RESULT = 'phone.PhoneCall'

    def __init__(self, user_id: 'TLObject', g_a_hash: bytes, protocol: 'TLObject', video: bool = None, random_id: int = None):
        self.video = video
        self.user_id = user_id
        self.random_id = random_id
        self.g_a_hash = g_a_hash
        self.protocol = protocol


@register
class AcceptCallRequest(TLRequest):
    """
    TL: phone.acceptCall  (0x3bd2b4a0)
    Returns: phone.PhoneCall

    peer: InputPhoneCall
    g_b: bytes
    protocol: PhoneCallProtocol
    """
    CONSTRUCTOR_ID = 0x3bd2b4a0
    QUALNAME = 'phone.acceptCall'
    _PARAMS = (
        ('peer', 'peer', 'InputPhoneCall'),
        ('g_b', 'g_b', 'bytes'),
        ('protocol', 'protocol', 'PhoneCallProtocol'),
    )
    _RESULT = 'phone.PhoneCall'

    def __init__(self, peer: 'TLObject', g_b: bytes, protocol: 'TLObject'):
        self.peer = peer
        self.g_b = g_b
        self.protocol = protocol


@register
class ConfirmCallRequest(TLRequest):
    """
    TL: phone.confirmCall  (0x2efe1722)
    Returns: phone.PhoneCall

    peer: InputPhoneCall
    g_a: bytes
    key_fingerprint: long
    protocol: PhoneCallProtocol
    """
    CONSTRUCTOR_ID = 0x2efe1722
    QUALNAME = 'phone.confirmCall'
    _PARAMS = (
        ('peer', 'peer', 'InputPhoneCall'),
        ('g_a', 'g_a', 'bytes'),
        ('key_fingerprint', 'key_fingerprint', 'long'),
        ('protocol', 'protocol', 'PhoneCallProtocol'),
    )
    _RESULT = 'phone.PhoneCall'

    def __init__(self, peer: 'TLObject', g_a: bytes, key_fingerprint: int, protocol: 'TLObject'):
        self.peer = peer
        self.g_a = g_a
        self.key_fingerprint = key_fingerprint
        self.protocol = protocol


@register
class ReceivedCallRequest(TLRequest):
    """
    TL: phone.receivedCall  (0x17d54f61)
    Returns: Bool

    peer: InputPhoneCall
    """
    CONSTRUCTOR_ID = 0x17d54f61
    QUALNAME = 'phone.receivedCall'
    _PARAMS = (
        ('peer', 'peer', 'InputPhoneCall'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject'):
        self.peer = peer


@register
class DiscardCallRequest(TLRequest):
    """
    TL: phone.discardCall  (0xb2cbc1c0)
    Returns: Updates

    video: flags.0?true
    peer: InputPhoneCall
    duration: int
    reason: PhoneCallDiscardReason
    connection_id: long
    """
    CONSTRUCTOR_ID = 0xb2cbc1c0
    QUALNAME = 'phone.discardCall'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('video', 'video', 'flags.0?true'),
        ('peer', 'peer', 'InputPhoneCall'),
        ('duration', 'duration', 'int'),
        ('reason', 'reason', 'PhoneCallDiscardReason'),
        ('connection_id', 'connection_id', 'long'),
    )
    _RESULT = 'Updates'

    def __init__(self, peer: 'TLObject', duration: int, reason: 'TLObject', connection_id: int, video: bool = None):
        self.video = video
        self.peer = peer
        self.duration = duration
        self.reason = reason
        self.connection_id = connection_id


@register
class SetCallRatingRequest(TLRequest):
    """
    TL: phone.setCallRating  (0x59ead627)
    Returns: Updates

    user_initiative: flags.0?true
    peer: InputPhoneCall
    rating: int
    comment: string
    """
    CONSTRUCTOR_ID = 0x59ead627
    QUALNAME = 'phone.setCallRating'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('user_initiative', 'user_initiative', 'flags.0?true'),
        ('peer', 'peer', 'InputPhoneCall'),
        ('rating', 'rating', 'int'),
        ('comment', 'comment', 'string'),
    )
    _RESULT = 'Updates'

    def __init__(self, peer: 'TLObject', rating: int, comment: str, user_initiative: bool = None):
        self.user_initiative = user_initiative
        self.peer = peer
        self.rating = rating
        self.comment = comment


@register
class SaveCallDebugRequest(TLRequest):
    """
    TL: phone.saveCallDebug  (0x277add7e)
    Returns: Bool

    peer: InputPhoneCall
    debug: DataJSON
    """
    CONSTRUCTOR_ID = 0x277add7e
    QUALNAME = 'phone.saveCallDebug'
    _PARAMS = (
        ('peer', 'peer', 'InputPhoneCall'),
        ('debug', 'debug', 'DataJSON'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject', debug: 'TLObject'):
        self.peer = peer
        self.debug = debug


@register
class SendSignalingDataRequest(TLRequest):
    """
    TL: phone.sendSignalingData  (0xff7a9383)
    Returns: Bool

    peer: InputPhoneCall
    data: bytes
    """
    CONSTRUCTOR_ID = 0xff7a9383
    QUALNAME = 'phone.sendSignalingData'
    _PARAMS = (
        ('peer', 'peer', 'InputPhoneCall'),
        ('data', 'data', 'bytes'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject', data: bytes):
        self.peer = peer
        self.data = data


@register
class CreateGroupCallRequest(TLRequest):
    """
    TL: phone.createGroupCall  (0x48cdc6d8)
    Returns: Updates

    peer: InputPeer
    random_id: int
    title: flags.0?string
    schedule_date: flags.1?int
    """
    CONSTRUCTOR_ID = 0x48cdc6d8
    QUALNAME = 'phone.createGroupCall'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('peer', 'peer', 'InputPeer'),
        ('random_id', 'random_id', 'int'),
        ('title', 'title', 'flags.0?string'),
        ('schedule_date', 'schedule_date', 'flags.1?int'),
    )
    _RESULT = 'Updates'

    def __init__(self, peer: 'TLObject', random_id: int = None, title: str = None, schedule_date: int = None):
        self.peer = peer
        self.random_id = random_id
        self.title = title
        self.schedule_date = schedule_date


@register
class JoinGroupCallRequest(TLRequest):
    """
    TL: phone.joinGroupCall  (0xb132ff7b)
    Returns: Updates

    muted: flags.0?true
    video_stopped: flags.2?true
    call: InputGroupCall
    join_as: InputPeer
    invite_hash: flags.1?string
    params: DataJSON
    """
    CONSTRUCTOR_ID = 0xb132ff7b
    QUALNAME = 'phone.joinGroupCall'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('muted', 'muted', 'flags.0?true'),
        ('video_stopped', 'video_stopped', 'flags.2?true'),
        ('call', 'call', 'InputGroupCall'),
        ('join_as', 'join_as', 'InputPeer'),
        ('invite_hash', 'invite_hash', 'flags.1?string'),
        ('params', 'params', 'DataJSON'),
    )
    _RESULT = 'Updates'

    def __init__(self, call: 'TLObject', join_as: 'TLObject', params: 'TLObject', muted: bool = None, video_stopped: bool = None, invite_hash: str = None):
        self.muted = muted
        self.video_stopped = video_stopped
        self.call = call
        self.join_as = join_as
        self.invite_hash = invite_hash
        self.params = params


@register
class LeaveGroupCallRequest(TLRequest):
    """
    TL: phone.leaveGroupCall  (0x500377f9)
    Returns: Updates

    call: InputGroupCall
    source: int
    """
    CONSTRUCTOR_ID = 0x500377f9
    QUALNAME = 'phone.leaveGroupCall'
    _PARAMS = (
        ('call', 'call', 'InputGroupCall'),
        ('source', 'source', 'int'),
    )
    _RESULT = 'Updates'

    def __init__(self, call: 'TLObject', source: int):
        self.call = call
        self.source = source


@register
class InviteToGroupCallRequest(TLRequest):
    """
    TL: phone.inviteToGroupCall  (0x7b393160)
    Returns: Updates

    call: InputGroupCall
    users: Vector<InputUser>
    """
    CONSTRUCTOR_ID = 0x7b393160
    QUALNAME = 'phone.inviteToGroupCall'
    _PARAMS = (
        ('call', 'call', 'InputGroupCall'),
        ('users', 'users', 'Vector<InputUser>'),
    )
    _RESULT = 'Updates'

    def __init__(self, call: 'TLObject', users: list):
        self.call = call
        self.users = users


@register
class DiscardGroupCallRequest(TLRequest):
    """
    TL: phone.discardGroupCall  (0x7a777135)
    Returns: Updates

    call: InputGroupCall
    """
    CONSTRUCTOR_ID = 0x7a777135
    QUALNAME = 'phone.discardGroupCall'
    _PARAMS = (
        ('call', 'call', 'InputGroupCall'),
    )
    _RESULT = 'Updates'

    def __init__(self, call: 'TLObject'):
        self.call = call


@register
class ToggleGroupCallSettingsRequest(TLRequest):
    """
    TL: phone.toggleGroupCallSettings  (0x74bbb43d)
    Returns: Updates

    reset_invite_hash: flags.1?true
    call: InputGroupCall
    join_muted: flags.0?Bool
    """
    CONSTRUCTOR_ID = 0x74bbb43d
    QUALNAME = 'phone.toggleGroupCallSettings'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('reset_invite_hash', 'reset_invite_hash', 'flags.1?true'),
        ('call', 'call', 'InputGroupCall'),
        ('join_muted', 'join_muted', 'flags.0?Bool'),
    )
    _RESULT = 'Updates'

    def __init__(self, call: 'TLObject', reset_invite_hash: bool = None, join_muted: bool = None):
        self.reset_invite_hash = reset_invite_hash
        self.call = call
        self.join_muted = join_muted


@register
class GetGroupCallRequest(TLRequest):
    """
    TL: phone.getGroupCall  (0x041845db)
    Returns: phone.GroupCall

    call: InputGroupCall
    limit: int
    """
    CONSTRUCTOR_ID = 0x041845db
    QUALNAME = 'phone.getGroupCall'
    _PARAMS = (
        ('call', 'call', 'InputGroupCall'),
        ('limit', 'limit', 'int'),
    )
    _RESULT = 'phone.GroupCall'

    def __init__(self, call: 'TLObject', limit: int):
        self.call = call
        self.limit = limit


@register
class GetGroupParticipantsRequest(TLRequest):
    """
    TL: phone.getGroupParticipants  (0xc558d8ab)
    Returns: phone.GroupParticipants

    call: InputGroupCall
    ids: Vector<InputPeer>
    sources: Vector<int>
    offset: string
    limit: int
    """
    CONSTRUCTOR_ID = 0xc558d8ab
    QUALNAME = 'phone.getGroupParticipants'
    _PARAMS = (
        ('call', 'call', 'InputGroupCall'),
        ('ids', 'ids', 'Vector<InputPeer>'),
        ('sources', 'sources', 'Vector<int>'),
        ('offset', 'offset', 'string'),
        ('limit', 'limit', 'int'),
    )
    _RESULT = 'phone.GroupParticipants'

    def __init__(self, call: 'TLObject', ids: list, sources: list, offset: str, limit: int):
        self.call = call
        self.ids = ids
        self.sources = sources
        self.offset = offset
        self.limit = limit


@register
class CheckGroupCallRequest(TLRequest):
    """
    TL: phone.checkGroupCall  (0xb59cf977)
    Returns: Vector<int>

    call: InputGroupCall
    sources: Vector<int>
    """
    CONSTRUCTOR_ID = 0xb59cf977
    QUALNAME = 'phone.checkGroupCall'
    _PARAMS = (
        ('call', 'call', 'InputGroupCall'),
        ('sources', 'sources', 'Vector<int>'),
    )
    _RESULT = 'Vector<int>'

    def __init__(self, call: 'TLObject', sources: list):
        self.call = call
        self.sources = sources


@register
class ToggleGroupCallRecordRequest(TLRequest):
    """
    TL: phone.toggleGroupCallRecord  (0xf128c708)
    Returns: Updates

    start: flags.0?true
    video: flags.2?true
    call: InputGroupCall
    title: flags.1?string
    video_portrait: flags.2?Bool
    """
    CONSTRUCTOR_ID = 0xf128c708
    QUALNAME = 'phone.toggleGroupCallRecord'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('start', 'start', 'flags.0?true'),
        ('video', 'video', 'flags.2?true'),
        ('call', 'call', 'InputGroupCall'),
        ('title', 'title', 'flags.1?string'),
        ('video_portrait', 'video_portrait', 'flags.2?Bool'),
    )
    _RESULT = 'Updates'

    def __init__(self, call: 'TLObject', start: bool = None, video: bool = None, title: str = None, video_portrait: bool = None):
        self.start = start
        self.video = video
        self.call = call
        self.title = title
        self.video_portrait = video_portrait


@register
class EditGroupCallParticipantRequest(TLRequest):
    """
    TL: phone.editGroupCallParticipant  (0xa5273abf)
    Returns: Updates

    call: InputGroupCall
    participant: InputPeer
    muted: flags.0?Bool
    volume: flags.1?int
    raise_hand: flags.2?Bool
    video_stopped: flags.3?Bool
    video_paused: flags.4?Bool
    presentation_paused: flags.5?Bool
    """
    CONSTRUCTOR_ID = 0xa5273abf
    QUALNAME = 'phone.editGroupCallParticipant'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('call', 'call', 'InputGroupCall'),
        ('participant', 'participant', 'InputPeer'),
        ('muted', 'muted', 'flags.0?Bool'),
        ('volume', 'volume', 'flags.1?int'),
        ('raise_hand', 'raise_hand', 'flags.2?Bool'),
        ('video_stopped', 'video_stopped', 'flags.3?Bool'),
        ('video_paused', 'video_paused', 'flags.4?Bool'),
        ('presentation_paused', 'presentation_paused', 'flags.5?Bool'),
    )
    _RESULT = 'Updates'

    def __init__(self, call: 'TLObject', participant: 'TLObject', muted: bool = None, volume: int = None, raise_hand: bool = None, video_stopped: bool = None, video_paused: bool = None, presentation_paused: bool = None):
        self.call = call
        self.participant = participant
        self.muted = muted
        self.volume = volume
        self.raise_hand = raise_hand
        self.video_stopped = video_stopped
        self.video_paused = video_paused
        self.presentation_paused = presentation_paused


@register
class EditGroupCallTitleRequest(TLRequest):
    """
    TL: phone.editGroupCallTitle  (0x1ca6ac0a)
    Returns: Updates

    call: InputGroupCall
    title: string
    """
    CONSTRUCTOR_ID = 0x1ca6ac0a
    QUALNAME = 'phone.editGroupCallTitle'
    _PARAMS = (
        ('call', 'call', 'InputGroupCall'),
        ('title', 'title', 'string'),
    )
    _RESULT = 'Updates'

    def __init__(self, call: 'TLObject', title: str):
        self.call = call
        self.title = title


@register
class GetGroupCallJoinAsRequest(TLRequest):
    """
    TL: phone.getGroupCallJoinAs  (0xef7c213a)
    Returns: phone.JoinAsPeers

    peer: InputPeer
    """
    CONSTRUCTOR_ID = 0xef7c213a
    QUALNAME = 'phone.getGroupCallJoinAs'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
    )
    _RESULT = 'phone.JoinAsPeers'

    def __init__(self, peer: 'TLObject'):
        self.peer = peer


@register
class ExportGroupCallInviteRequest(TLRequest):
    """
    TL: phone.exportGroupCallInvite  (0xe6aa647f)
    Returns: phone.ExportedGroupCallInvite

    can_self_unmute: flags.0?true
    call: InputGroupCall
    """
    CONSTRUCTOR_ID = 0xe6aa647f
    QUALNAME = 'phone.exportGroupCallInvite'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('can_self_unmute', 'can_self_unmute', 'flags.0?true'),
        ('call', 'call', 'InputGroupCall'),
    )
    _RESULT = 'phone.ExportedGroupCallInvite'

    def __init__(self, call: 'TLObject', can_self_unmute: bool = None):
        self.can_self_unmute = can_self_unmute
        self.call = call


@register
class ToggleGroupCallStartSubscriptionRequest(TLRequest):
    """
    TL: phone.toggleGroupCallStartSubscription  (0x219c34e6)
    Returns: Updates

    call: InputGroupCall
    subscribed: Bool
    """
    CONSTRUCTOR_ID = 0x219c34e6
    QUALNAME = 'phone.toggleGroupCallStartSubscription'
    _PARAMS = (
        ('call', 'call', 'InputGroupCall'),
        ('subscribed', 'subscribed', 'Bool'),
    )
    _RESULT = 'Updates'

    def __init__(self, call: 'TLObject', subscribed: bool):
        self.call = call
        self.subscribed = subscribed


@register
class StartScheduledGroupCallRequest(TLRequest):
    """
    TL: phone.startScheduledGroupCall  (0x5680e342)
    Returns: Updates

    call: InputGroupCall
    """
    CONSTRUCTOR_ID = 0x5680e342
    QUALNAME = 'phone.startScheduledGroupCall'
    _PARAMS = (
        ('call', 'call', 'InputGroupCall'),
    )
    _RESULT = 'Updates'

    def __init__(self, call: 'TLObject'):
        self.call = call


@register
class SaveDefaultGroupCallJoinAsRequest(TLRequest):
    """
    TL: phone.saveDefaultGroupCallJoinAs  (0x575e1f8c)
    Returns: Bool

    peer: InputPeer
    join_as: InputPeer
    """
    CONSTRUCTOR_ID = 0x575e1f8c
    QUALNAME = 'phone.saveDefaultGroupCallJoinAs'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('join_as', 'join_as', 'InputPeer'),
    )
    _RESULT = 'Bool'

    def __init__(self, peer: 'TLObject', join_as: 'TLObject'):
        self.peer = peer
        self.join_as = join_as


@register
class JoinGroupCallPresentationRequest(TLRequest):
    """
    TL: phone.joinGroupCallPresentation  (0xcbea6bc4)
    Returns: Updates

    call: InputGroupCall
    params: DataJSON
    """
    CONSTRUCTOR_ID = 0xcbea6bc4
    QUALNAME = 'phone.joinGroupCallPresentation'
    _PARAMS = (
        ('call', 'call', 'InputGroupCall'),
        ('params', 'params', 'DataJSON'),
    )
    _RESULT = 'Updates'

    def __init__(self, call: 'TLObject', params: 'TLObject'):
        self.call = call
        self.params = params


@register
class LeaveGroupCallPresentationRequest(TLRequest):
    """
    TL: phone.leaveGroupCallPresentation  (0x1c50d144)
    Returns: Updates

    call: InputGroupCall
    """
    CONSTRUCTOR_ID = 0x1c50d144
    QUALNAME = 'phone.leaveGroupCallPresentation'
    _PARAMS = (
        ('call', 'call', 'InputGroupCall'),
    )
    _RESULT = 'Updates'

    def __init__(self, call: 'TLObject'):
        self.call = call
