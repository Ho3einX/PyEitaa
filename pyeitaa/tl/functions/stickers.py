"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, TLRequest, register
from ...helpers import generate_random_long


@register
class CreateStickerSetRequest(TLRequest):
    """
    TL: stickers.createStickerSet  (0x9021ab67)
    Returns: messages.StickerSet

    masks: flags.0?true
    animated: flags.1?true
    user_id: InputUser
    title: string
    short_name: string
    thumb: flags.2?InputDocument
    stickers: Vector<InputStickerSetItem>
    software: flags.3?string
    """
    CONSTRUCTOR_ID = 0x9021ab67
    QUALNAME = 'stickers.createStickerSet'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('masks', 'masks', 'flags.0?true'),
        ('animated', 'animated', 'flags.1?true'),
        ('user_id', 'user_id', 'InputUser'),
        ('title', 'title', 'string'),
        ('short_name', 'short_name', 'string'),
        ('thumb', 'thumb', 'flags.2?InputDocument'),
        ('stickers', 'stickers', 'Vector<InputStickerSetItem>'),
        ('software', 'software', 'flags.3?string'),
    )
    _RESULT = 'messages.StickerSet'

    def __init__(self, user_id: 'TLObject', title: str, short_name: str, stickers: list, masks: bool = None, animated: bool = None, thumb: 'TLObject' = None, software: str = None):
        self.masks = masks
        self.animated = animated
        self.user_id = user_id
        self.title = title
        self.short_name = short_name
        self.thumb = thumb
        self.stickers = stickers
        self.software = software


@register
class RemoveStickerFromSetRequest(TLRequest):
    """
    TL: stickers.removeStickerFromSet  (0xf7760f51)
    Returns: messages.StickerSet

    sticker: InputDocument
    """
    CONSTRUCTOR_ID = 0xf7760f51
    QUALNAME = 'stickers.removeStickerFromSet'
    _PARAMS = (
        ('sticker', 'sticker', 'InputDocument'),
    )
    _RESULT = 'messages.StickerSet'

    def __init__(self, sticker: 'TLObject'):
        self.sticker = sticker


@register
class ChangeStickerPositionRequest(TLRequest):
    """
    TL: stickers.changeStickerPosition  (0xffb6d4ca)
    Returns: messages.StickerSet

    sticker: InputDocument
    position: int
    """
    CONSTRUCTOR_ID = 0xffb6d4ca
    QUALNAME = 'stickers.changeStickerPosition'
    _PARAMS = (
        ('sticker', 'sticker', 'InputDocument'),
        ('position', 'position', 'int'),
    )
    _RESULT = 'messages.StickerSet'

    def __init__(self, sticker: 'TLObject', position: int):
        self.sticker = sticker
        self.position = position


@register
class AddStickerToSetRequest(TLRequest):
    """
    TL: stickers.addStickerToSet  (0x8653febe)
    Returns: messages.StickerSet

    stickerset: InputStickerSet
    sticker: InputStickerSetItem
    """
    CONSTRUCTOR_ID = 0x8653febe
    QUALNAME = 'stickers.addStickerToSet'
    _PARAMS = (
        ('stickerset', 'stickerset', 'InputStickerSet'),
        ('sticker', 'sticker', 'InputStickerSetItem'),
    )
    _RESULT = 'messages.StickerSet'

    def __init__(self, stickerset: 'TLObject', sticker: 'TLObject'):
        self.stickerset = stickerset
        self.sticker = sticker


@register
class SetStickerSetThumbRequest(TLRequest):
    """
    TL: stickers.setStickerSetThumb  (0x9a364e30)
    Returns: messages.StickerSet

    stickerset: InputStickerSet
    thumb: InputDocument
    """
    CONSTRUCTOR_ID = 0x9a364e30
    QUALNAME = 'stickers.setStickerSetThumb'
    _PARAMS = (
        ('stickerset', 'stickerset', 'InputStickerSet'),
        ('thumb', 'thumb', 'InputDocument'),
    )
    _RESULT = 'messages.StickerSet'

    def __init__(self, stickerset: 'TLObject', thumb: 'TLObject'):
        self.stickerset = stickerset
        self.thumb = thumb


@register
class CheckShortNameRequest(TLRequest):
    """
    TL: stickers.checkShortName  (0x284b3639)
    Returns: Bool

    short_name: string
    """
    CONSTRUCTOR_ID = 0x284b3639
    QUALNAME = 'stickers.checkShortName'
    _PARAMS = (
        ('short_name', 'short_name', 'string'),
    )
    _RESULT = 'Bool'

    def __init__(self, short_name: str):
        self.short_name = short_name


@register
class SuggestShortNameRequest(TLRequest):
    """
    TL: stickers.suggestShortName  (0x4dafc503)
    Returns: stickers.SuggestedShortName

    title: string
    """
    CONSTRUCTOR_ID = 0x4dafc503
    QUALNAME = 'stickers.suggestShortName'
    _PARAMS = (
        ('title', 'title', 'string'),
    )
    _RESULT = 'stickers.SuggestedShortName'

    def __init__(self, title: str):
        self.title = title
