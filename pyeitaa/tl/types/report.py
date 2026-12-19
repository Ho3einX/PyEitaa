"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, register


@register
class Reason(TLObject):
    """
    TL: report.reason  (0x137d7955)
    Type: report.Reason

    has_comment: flags.0?true
    subject_id: int
    id: int
    title: string
    """
    CONSTRUCTOR_ID = 0x137d7955
    QUALNAME = 'report.reason'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('has_comment', 'has_comment', 'flags.0?true'),
        ('subject_id', 'subject_id', 'int'),
        ('id', 'id', 'int'),
        ('title', 'title', 'string'),
    )

    def __init__(self, subject_id: int, id: int, title: str, has_comment: bool = None):
        self.has_comment = has_comment
        self.subject_id = subject_id
        self.id = id
        self.title = title
