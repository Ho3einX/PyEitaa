"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, TLRequest, register
from ...helpers import generate_random_long


@register
class GetBroadcastStatsRequest(TLRequest):
    """
    TL: stats.getBroadcastStats  (0xab42441a)
    Returns: stats.BroadcastStats

    dark: flags.0?true
    channel: InputChannel
    """
    CONSTRUCTOR_ID = 0xab42441a
    QUALNAME = 'stats.getBroadcastStats'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('dark', 'dark', 'flags.0?true'),
        ('channel', 'channel', 'InputChannel'),
    )
    _RESULT = 'stats.BroadcastStats'

    def __init__(self, channel: 'TLObject', dark: bool = None):
        self.dark = dark
        self.channel = channel


@register
class LoadAsyncGraphRequest(TLRequest):
    """
    TL: stats.loadAsyncGraph  (0x621d5fa0)
    Returns: StatsGraph

    token: string
    x: flags.0?long
    """
    CONSTRUCTOR_ID = 0x621d5fa0
    QUALNAME = 'stats.loadAsyncGraph'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('token', 'token', 'string'),
        ('x', 'x', 'flags.0?long'),
    )
    _RESULT = 'StatsGraph'

    def __init__(self, token: str, x: int = None):
        self.token = token
        self.x = x


@register
class GetMegagroupStatsRequest(TLRequest):
    """
    TL: stats.getMegagroupStats  (0xdcdf8607)
    Returns: stats.MegagroupStats

    dark: flags.0?true
    channel: InputChannel
    """
    CONSTRUCTOR_ID = 0xdcdf8607
    QUALNAME = 'stats.getMegagroupStats'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('dark', 'dark', 'flags.0?true'),
        ('channel', 'channel', 'InputChannel'),
    )
    _RESULT = 'stats.MegagroupStats'

    def __init__(self, channel: 'TLObject', dark: bool = None):
        self.dark = dark
        self.channel = channel


@register
class GetMessagePublicForwardsRequest(TLRequest):
    """
    TL: stats.getMessagePublicForwards  (0x5630281b)
    Returns: messages.Messages

    channel: InputChannel
    msg_id: int
    offset_rate: int
    offset_peer: InputPeer
    offset_id: int
    limit: int
    """
    CONSTRUCTOR_ID = 0x5630281b
    QUALNAME = 'stats.getMessagePublicForwards'
    _PARAMS = (
        ('channel', 'channel', 'InputChannel'),
        ('msg_id', 'msg_id', 'int'),
        ('offset_rate', 'offset_rate', 'int'),
        ('offset_peer', 'offset_peer', 'InputPeer'),
        ('offset_id', 'offset_id', 'int'),
        ('limit', 'limit', 'int'),
    )
    _RESULT = 'messages.Messages'

    def __init__(self, channel: 'TLObject', msg_id: int, offset_rate: int, offset_peer: 'TLObject', offset_id: int, limit: int):
        self.channel = channel
        self.msg_id = msg_id
        self.offset_rate = offset_rate
        self.offset_peer = offset_peer
        self.offset_id = offset_id
        self.limit = limit


@register
class GetMessageStatsRequest(TLRequest):
    """
    TL: stats.getMessageStats  (0xb6e0a3f5)
    Returns: stats.MessageStats

    dark: flags.0?true
    channel: InputChannel
    msg_id: int
    """
    CONSTRUCTOR_ID = 0xb6e0a3f5
    QUALNAME = 'stats.getMessageStats'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('dark', 'dark', 'flags.0?true'),
        ('channel', 'channel', 'InputChannel'),
        ('msg_id', 'msg_id', 'int'),
    )
    _RESULT = 'stats.MessageStats'

    def __init__(self, channel: 'TLObject', msg_id: int, dark: bool = None):
        self.dark = dark
        self.channel = channel
        self.msg_id = msg_id
