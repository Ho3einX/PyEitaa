"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, TLRequest, register
from ...helpers import generate_random_long


@register
class SendCustomRequestRequest(TLRequest):
    """
    TL: bots.sendCustomRequest  (0xaa2769ed)
    Returns: DataJSON

    custom_method: string
    params: DataJSON
    """
    CONSTRUCTOR_ID = 0xaa2769ed
    QUALNAME = 'bots.sendCustomRequest'
    _PARAMS = (
        ('custom_method', 'custom_method', 'string'),
        ('params', 'params', 'DataJSON'),
    )
    _RESULT = 'DataJSON'

    def __init__(self, custom_method: str, params: 'TLObject'):
        self.custom_method = custom_method
        self.params = params


@register
class AnswerWebhookJSONQueryRequest(TLRequest):
    """
    TL: bots.answerWebhookJSONQuery  (0xe6213f4d)
    Returns: Bool

    query_id: long
    data: DataJSON
    """
    CONSTRUCTOR_ID = 0xe6213f4d
    QUALNAME = 'bots.answerWebhookJSONQuery'
    _PARAMS = (
        ('query_id', 'query_id', 'long'),
        ('data', 'data', 'DataJSON'),
    )
    _RESULT = 'Bool'

    def __init__(self, query_id: int, data: 'TLObject'):
        self.query_id = query_id
        self.data = data


@register
class SetBotCommandsRequest(TLRequest):
    """
    TL: bots.setBotCommands  (0x0517165a)
    Returns: Bool

    scope: BotCommandScope
    lang_code: string
    commands: Vector<BotCommand>
    """
    CONSTRUCTOR_ID = 0x0517165a
    QUALNAME = 'bots.setBotCommands'
    _PARAMS = (
        ('scope', 'scope', 'BotCommandScope'),
        ('lang_code', 'lang_code', 'string'),
        ('commands', 'commands', 'Vector<BotCommand>'),
    )
    _RESULT = 'Bool'

    def __init__(self, scope: 'TLObject', lang_code: str, commands: list):
        self.scope = scope
        self.lang_code = lang_code
        self.commands = commands


@register
class ResetBotCommandsRequest(TLRequest):
    """
    TL: bots.resetBotCommands  (0x3d8de0f9)
    Returns: Bool

    scope: BotCommandScope
    lang_code: string
    """
    CONSTRUCTOR_ID = 0x3d8de0f9
    QUALNAME = 'bots.resetBotCommands'
    _PARAMS = (
        ('scope', 'scope', 'BotCommandScope'),
        ('lang_code', 'lang_code', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, scope: 'TLObject', lang_code: str):
        self.scope = scope
        self.lang_code = lang_code


@register
class GetBotCommandsRequest(TLRequest):
    """
    TL: bots.getBotCommands  (0xe34c0dd6)
    Returns: Vector<BotCommand>

    scope: BotCommandScope
    lang_code: string
    """
    CONSTRUCTOR_ID = 0xe34c0dd6
    QUALNAME = 'bots.getBotCommands'
    _PARAMS = (
        ('scope', 'scope', 'BotCommandScope'),
        ('lang_code', 'lang_code', 'string'),
    )
    _RESULT = 'Vector<BotCommand>'

    def __init__(self, scope: 'TLObject', lang_code: str):
        self.scope = scope
        self.lang_code = lang_code


@register
class SetBotMenuButtonRequest(TLRequest):
    """
    TL: bots.setBotMenuButton  (0x4504d54f)
    Returns: Bool

    user_id: InputUser
    button: BotMenuButton
    """
    CONSTRUCTOR_ID = 0x4504d54f
    QUALNAME = 'bots.setBotMenuButton'
    _PARAMS = (
        ('user_id', 'user_id', 'InputUser'),
        ('button', 'button', 'BotMenuButton'),
    )
    _RESULT = 'Bool'

    def __init__(self, user_id: 'TLObject', button: 'TLObject'):
        self.user_id = user_id
        self.button = button


@register
class GetBotMenuButtonRequest(TLRequest):
    """
    TL: bots.getBotMenuButton  (0x9c60eb28)
    Returns: BotMenuButton

    user_id: InputUser
    """
    CONSTRUCTOR_ID = 0x9c60eb28
    QUALNAME = 'bots.getBotMenuButton'
    _PARAMS = (
        ('user_id', 'user_id', 'InputUser'),
    )
    _RESULT = 'BotMenuButton'

    def __init__(self, user_id: 'TLObject'):
        self.user_id = user_id


@register
class InvokeWebViewCustomMethodRequest(TLRequest):
    """
    TL: bots.invokeWebViewCustomMethod  (0x087fc5e7)
    Returns: DataJSON

    bot: InputUser
    custom_method: string
    params: DataJSON
    """
    CONSTRUCTOR_ID = 0x087fc5e7
    QUALNAME = 'bots.invokeWebViewCustomMethod'
    _PARAMS = (
        ('bot', 'bot', 'InputUser'),
        ('custom_method', 'custom_method', 'string'),
        ('params', 'params', 'DataJSON'),
    )
    _RESULT = 'DataJSON'

    def __init__(self, bot: 'TLObject', custom_method: str, params: 'TLObject'):
        self.bot = bot
        self.custom_method = custom_method
        self.params = params


@register
class CanSendMessageRequest(TLRequest):
    """
    TL: bots.canSendMessage  (0x1359f4e6)
    Returns: Bool

    bot: InputUser
    """
    CONSTRUCTOR_ID = 0x1359f4e6
    QUALNAME = 'bots.canSendMessage'
    _PARAMS = (
        ('bot', 'bot', 'InputUser'),
    )
    _RESULT = 'Bool'

    def __init__(self, bot: 'TLObject'):
        self.bot = bot


@register
class AllowSendMessageRequest(TLRequest):
    """
    TL: bots.allowSendMessage  (0xf132e3ef)
    Returns: Updates

    bot: InputUser
    """
    CONSTRUCTOR_ID = 0xf132e3ef
    QUALNAME = 'bots.allowSendMessage'
    _PARAMS = (
        ('bot', 'bot', 'InputUser'),
    )
    _RESULT = 'Updates'

    def __init__(self, bot: 'TLObject'):
        self.bot = bot


@register
class SetBotInfoRequest(TLRequest):
    """
    TL: bots.setBotInfo  (0x10cf3123)
    Returns: Bool

    bot: flags.2?InputUser
    lang_code: string
    name: flags.3?string
    about: flags.0?string
    description: flags.1?string
    """
    CONSTRUCTOR_ID = 0x10cf3123
    QUALNAME = 'bots.setBotInfo'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('bot', 'bot', 'flags.2?InputUser'),
        ('lang_code', 'lang_code', 'string'),
        ('name', 'name', 'flags.3?string'),
        ('about', 'about', 'flags.0?string'),
        ('description', 'description', 'flags.1?string'),
    )
    _RESULT = 'Bool'

    def __init__(self, lang_code: str, bot: 'TLObject' = None, name: str = None, about: str = None, description: str = None):
        self.bot = bot
        self.lang_code = lang_code
        self.name = name
        self.about = about
        self.description = description


@register
class GetBotInfoRequest(TLRequest):
    """
    TL: bots.getBotInfo  (0xdcd914fd)
    Returns: bots.BotInfo

    bot: flags.0?InputUser
    lang_code: string
    """
    CONSTRUCTOR_ID = 0xdcd914fd
    QUALNAME = 'bots.getBotInfo'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('bot', 'bot', 'flags.0?InputUser'),
        ('lang_code', 'lang_code', 'string'),
    )
    _RESULT = 'bots.BotInfo'

    def __init__(self, lang_code: str, bot: 'TLObject' = None):
        self.bot = bot
        self.lang_code = lang_code


@register
class GetPopularAppBotsRequest(TLRequest):
    """
    TL: bots.getPopularAppBots  (0xc2510192)
    Returns: bots.PopularAppBots

    offset: string
    limit: int
    """
    CONSTRUCTOR_ID = 0xc2510192
    QUALNAME = 'bots.getPopularAppBots'
    _PARAMS = (
        ('offset', 'offset', 'string'),
        ('limit', 'limit', 'int'),
    )
    _RESULT = 'bots.PopularAppBots'

    def __init__(self, offset: str, limit: int):
        self.offset = offset
        self.limit = limit
