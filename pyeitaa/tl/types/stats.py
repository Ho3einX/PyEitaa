"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, register


@register
class BroadcastStats(TLObject):
    """
    TL: stats.broadcastStats  (0xbdf78394)
    Type: stats.BroadcastStats

    period: StatsDateRangeDays
    followers: StatsAbsValueAndPrev
    views_per_post: StatsAbsValueAndPrev
    shares_per_post: StatsAbsValueAndPrev
    enabled_notifications: StatsPercentValue
    growth_graph: StatsGraph
    followers_graph: StatsGraph
    mute_graph: StatsGraph
    top_hours_graph: StatsGraph
    interactions_graph: StatsGraph
    iv_interactions_graph: StatsGraph
    views_by_source_graph: StatsGraph
    new_followers_by_source_graph: StatsGraph
    languages_graph: StatsGraph
    recent_message_interactions: Vector<MessageInteractionCounters>
    """
    CONSTRUCTOR_ID = 0xbdf78394
    QUALNAME = 'stats.broadcastStats'
    _PARAMS = (
        ('period', 'period', 'StatsDateRangeDays'),
        ('followers', 'followers', 'StatsAbsValueAndPrev'),
        ('views_per_post', 'views_per_post', 'StatsAbsValueAndPrev'),
        ('shares_per_post', 'shares_per_post', 'StatsAbsValueAndPrev'),
        ('enabled_notifications', 'enabled_notifications', 'StatsPercentValue'),
        ('growth_graph', 'growth_graph', 'StatsGraph'),
        ('followers_graph', 'followers_graph', 'StatsGraph'),
        ('mute_graph', 'mute_graph', 'StatsGraph'),
        ('top_hours_graph', 'top_hours_graph', 'StatsGraph'),
        ('interactions_graph', 'interactions_graph', 'StatsGraph'),
        ('iv_interactions_graph', 'iv_interactions_graph', 'StatsGraph'),
        ('views_by_source_graph', 'views_by_source_graph', 'StatsGraph'),
        ('new_followers_by_source_graph', 'new_followers_by_source_graph', 'StatsGraph'),
        ('languages_graph', 'languages_graph', 'StatsGraph'),
        ('recent_message_interactions', 'recent_message_interactions', 'Vector<MessageInteractionCounters>'),
    )

    def __init__(self, period: 'TLObject', followers: 'TLObject', views_per_post: 'TLObject', shares_per_post: 'TLObject', enabled_notifications: 'TLObject', growth_graph: 'TLObject', followers_graph: 'TLObject', mute_graph: 'TLObject', top_hours_graph: 'TLObject', interactions_graph: 'TLObject', iv_interactions_graph: 'TLObject', views_by_source_graph: 'TLObject', new_followers_by_source_graph: 'TLObject', languages_graph: 'TLObject', recent_message_interactions: list):
        self.period = period
        self.followers = followers
        self.views_per_post = views_per_post
        self.shares_per_post = shares_per_post
        self.enabled_notifications = enabled_notifications
        self.growth_graph = growth_graph
        self.followers_graph = followers_graph
        self.mute_graph = mute_graph
        self.top_hours_graph = top_hours_graph
        self.interactions_graph = interactions_graph
        self.iv_interactions_graph = iv_interactions_graph
        self.views_by_source_graph = views_by_source_graph
        self.new_followers_by_source_graph = new_followers_by_source_graph
        self.languages_graph = languages_graph
        self.recent_message_interactions = recent_message_interactions


@register
class MegagroupStats(TLObject):
    """
    TL: stats.megagroupStats  (0xef7ff916)
    Type: stats.MegagroupStats

    period: StatsDateRangeDays
    members: StatsAbsValueAndPrev
    messages: StatsAbsValueAndPrev
    viewers: StatsAbsValueAndPrev
    posters: StatsAbsValueAndPrev
    growth_graph: StatsGraph
    members_graph: StatsGraph
    new_members_by_source_graph: StatsGraph
    languages_graph: StatsGraph
    messages_graph: StatsGraph
    actions_graph: StatsGraph
    top_hours_graph: StatsGraph
    weekdays_graph: StatsGraph
    top_posters: Vector<StatsGroupTopPoster>
    top_admins: Vector<StatsGroupTopAdmin>
    top_inviters: Vector<StatsGroupTopInviter>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0xef7ff916
    QUALNAME = 'stats.megagroupStats'
    _PARAMS = (
        ('period', 'period', 'StatsDateRangeDays'),
        ('members', 'members', 'StatsAbsValueAndPrev'),
        ('messages', 'messages', 'StatsAbsValueAndPrev'),
        ('viewers', 'viewers', 'StatsAbsValueAndPrev'),
        ('posters', 'posters', 'StatsAbsValueAndPrev'),
        ('growth_graph', 'growth_graph', 'StatsGraph'),
        ('members_graph', 'members_graph', 'StatsGraph'),
        ('new_members_by_source_graph', 'new_members_by_source_graph', 'StatsGraph'),
        ('languages_graph', 'languages_graph', 'StatsGraph'),
        ('messages_graph', 'messages_graph', 'StatsGraph'),
        ('actions_graph', 'actions_graph', 'StatsGraph'),
        ('top_hours_graph', 'top_hours_graph', 'StatsGraph'),
        ('weekdays_graph', 'weekdays_graph', 'StatsGraph'),
        ('top_posters', 'top_posters', 'Vector<StatsGroupTopPoster>'),
        ('top_admins', 'top_admins', 'Vector<StatsGroupTopAdmin>'),
        ('top_inviters', 'top_inviters', 'Vector<StatsGroupTopInviter>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, period: 'TLObject', members: 'TLObject', messages: 'TLObject', viewers: 'TLObject', posters: 'TLObject', growth_graph: 'TLObject', members_graph: 'TLObject', new_members_by_source_graph: 'TLObject', languages_graph: 'TLObject', messages_graph: 'TLObject', actions_graph: 'TLObject', top_hours_graph: 'TLObject', weekdays_graph: 'TLObject', top_posters: list, top_admins: list, top_inviters: list, users: list):
        self.period = period
        self.members = members
        self.messages = messages
        self.viewers = viewers
        self.posters = posters
        self.growth_graph = growth_graph
        self.members_graph = members_graph
        self.new_members_by_source_graph = new_members_by_source_graph
        self.languages_graph = languages_graph
        self.messages_graph = messages_graph
        self.actions_graph = actions_graph
        self.top_hours_graph = top_hours_graph
        self.weekdays_graph = weekdays_graph
        self.top_posters = top_posters
        self.top_admins = top_admins
        self.top_inviters = top_inviters
        self.users = users


@register
class MessageStats(TLObject):
    """
    TL: stats.messageStats  (0x8999f295)
    Type: stats.MessageStats

    views_graph: StatsGraph
    """
    CONSTRUCTOR_ID = 0x8999f295
    QUALNAME = 'stats.messageStats'
    _PARAMS = (
        ('views_graph', 'views_graph', 'StatsGraph'),
    )

    def __init__(self, views_graph: 'TLObject'):
        self.views_graph = views_graph
