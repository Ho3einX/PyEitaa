"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, TLRequest, register
from ...helpers import generate_random_long


@register
class GetLangPackRequest(TLRequest):
    """
    TL: langpack.getLangPack  (0xf2f2330a)
    Returns: LangPackDifference

    lang_pack: string
    lang_code: string
    """
    CONSTRUCTOR_ID = 0xf2f2330a
    QUALNAME = 'langpack.getLangPack'
    _PARAMS = (
        ('lang_pack', 'lang_pack', 'string'),
        ('lang_code', 'lang_code', 'string'),
    )
    _RESULT = 'LangPackDifference'

    def __init__(self, lang_pack: str, lang_code: str):
        self.lang_pack = lang_pack
        self.lang_code = lang_code


@register
class GetStringsRequest(TLRequest):
    """
    TL: langpack.getStrings  (0xefea3803)
    Returns: Vector<LangPackString>

    lang_pack: string
    lang_code: string
    keys: Vector<string>
    """
    CONSTRUCTOR_ID = 0xefea3803
    QUALNAME = 'langpack.getStrings'
    _PARAMS = (
        ('lang_pack', 'lang_pack', 'string'),
        ('lang_code', 'lang_code', 'string'),
        ('keys', 'keys', 'Vector<string>'),
    )
    _RESULT = 'Vector<LangPackString>'

    def __init__(self, lang_pack: str, lang_code: str, keys: list):
        self.lang_pack = lang_pack
        self.lang_code = lang_code
        self.keys = keys


@register
class GetDifferenceRequest(TLRequest):
    """
    TL: langpack.getDifference  (0xcd984aa5)
    Returns: LangPackDifference

    lang_pack: string
    lang_code: string
    from_version: int
    """
    CONSTRUCTOR_ID = 0xcd984aa5
    QUALNAME = 'langpack.getDifference'
    _PARAMS = (
        ('lang_pack', 'lang_pack', 'string'),
        ('lang_code', 'lang_code', 'string'),
        ('from_version', 'from_version', 'int'),
    )
    _RESULT = 'LangPackDifference'

    def __init__(self, lang_pack: str, lang_code: str, from_version: int):
        self.lang_pack = lang_pack
        self.lang_code = lang_code
        self.from_version = from_version


@register
class GetLanguagesRequest(TLRequest):
    """
    TL: langpack.getLanguages  (0x42c6978f)
    Returns: Vector<LangPackLanguage>

    lang_pack: string
    """
    CONSTRUCTOR_ID = 0x42c6978f
    QUALNAME = 'langpack.getLanguages'
    _PARAMS = (
        ('lang_pack', 'lang_pack', 'string'),
    )
    _RESULT = 'Vector<LangPackLanguage>'

    def __init__(self, lang_pack: str):
        self.lang_pack = lang_pack


@register
class GetLanguageRequest(TLRequest):
    """
    TL: langpack.getLanguage  (0x6a596502)
    Returns: LangPackLanguage

    lang_pack: string
    lang_code: string
    """
    CONSTRUCTOR_ID = 0x6a596502
    QUALNAME = 'langpack.getLanguage'
    _PARAMS = (
        ('lang_pack', 'lang_pack', 'string'),
        ('lang_code', 'lang_code', 'string'),
    )
    _RESULT = 'LangPackLanguage'

    def __init__(self, lang_pack: str, lang_code: str):
        self.lang_pack = lang_pack
        self.lang_code = lang_code
