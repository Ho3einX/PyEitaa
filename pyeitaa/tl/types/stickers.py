"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, register


@register
class SuggestedShortName(TLObject):
    """
    TL: stickers.suggestedShortName  (0x85fea03f)
    Type: stickers.SuggestedShortName

    short_name: string
    """
    CONSTRUCTOR_ID = 0x85fea03f
    QUALNAME = 'stickers.suggestedShortName'
    _PARAMS = (
        ('short_name', 'short_name', 'string'),
    )

    def __init__(self, short_name: str):
        self.short_name = short_name
