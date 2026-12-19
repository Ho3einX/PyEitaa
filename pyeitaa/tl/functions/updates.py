"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, TLRequest, register
from ...helpers import generate_random_long


@register
class GetStateRequest(TLRequest):
    """
    TL: updates.getState  (0xedd4882a)
    Returns: updates.State
    """
    CONSTRUCTOR_ID = 0xedd4882a
    QUALNAME = 'updates.getState'
    _PARAMS = (
    )
    _RESULT = 'updates.State'

    def __init__(self):
        pass


@register
class GetDifferenceRequest(TLRequest):
    """
    TL: updates.getDifference  (0x25939651)
    Returns: updates.Difference

    pts: int
    pts_total_limit: flags.0?int
    date: int
    qts: int
    """
    CONSTRUCTOR_ID = 0x25939651
    QUALNAME = 'updates.getDifference'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('pts', 'pts', 'int'),
        ('pts_total_limit', 'pts_total_limit', 'flags.0?int'),
        ('date', 'date', 'int'),
        ('qts', 'qts', 'int'),
    )
    _RESULT = 'updates.Difference'

    def __init__(self, pts: int, date: int, qts: int, pts_total_limit: int = None):
        self.pts = pts
        self.pts_total_limit = pts_total_limit
        self.date = date
        self.qts = qts


@register
class GetChannelDifferenceRequest(TLRequest):
    """
    TL: updates.getChannelDifference  (0x03173d78)
    Returns: updates.ChannelDifference

    force: flags.0?true
    channel: InputChannel
    filter: ChannelMessagesFilter
    pts: int
    limit: int
    """
    CONSTRUCTOR_ID = 0x03173d78
    QUALNAME = 'updates.getChannelDifference'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('force', 'force', 'flags.0?true'),
        ('channel', 'channel', 'InputChannel'),
        ('filter', 'filter', 'ChannelMessagesFilter'),
        ('pts', 'pts', 'int'),
        ('limit', 'limit', 'int'),
    )
    _RESULT = 'updates.ChannelDifference'

    def __init__(self, channel: 'TLObject', filter: 'TLObject', pts: int, limit: int, force: bool = None):
        self.force = force
        self.channel = channel
        self.filter = filter
        self.pts = pts
        self.limit = limit
