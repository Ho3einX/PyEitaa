"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, TLRequest, register
from ...helpers import generate_random_long


@register
class GetReasonsRequest(TLRequest):
    """
    TL: report.getReasons  (0x2f36238a)
    Returns: Vector<report.Reason>

    lang: string
    """
    CONSTRUCTOR_ID = 0x2f36238a
    QUALNAME = 'report.getReasons'
    _PARAMS = (
        ('lang', 'lang', 'string'),
    )
    _RESULT = 'Vector<report.Reason>'

    def __init__(self, lang: str):
        self.lang = lang
