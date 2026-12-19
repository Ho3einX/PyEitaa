"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, register


@register
class FileUnknown(TLObject):
    """
    TL: storage.fileUnknown  (0xaa963b05)
    Type: storage.FileType
    """
    CONSTRUCTOR_ID = 0xaa963b05
    QUALNAME = 'storage.fileUnknown'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class FilePartial(TLObject):
    """
    TL: storage.filePartial  (0x40bc6f52)
    Type: storage.FileType
    """
    CONSTRUCTOR_ID = 0x40bc6f52
    QUALNAME = 'storage.filePartial'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class FileJpeg(TLObject):
    """
    TL: storage.fileJpeg  (0x007efe0e)
    Type: storage.FileType
    """
    CONSTRUCTOR_ID = 0x007efe0e
    QUALNAME = 'storage.fileJpeg'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class FileGif(TLObject):
    """
    TL: storage.fileGif  (0xcae1aadf)
    Type: storage.FileType
    """
    CONSTRUCTOR_ID = 0xcae1aadf
    QUALNAME = 'storage.fileGif'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class FilePng(TLObject):
    """
    TL: storage.filePng  (0x0a4f63c0)
    Type: storage.FileType
    """
    CONSTRUCTOR_ID = 0x0a4f63c0
    QUALNAME = 'storage.filePng'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class FilePdf(TLObject):
    """
    TL: storage.filePdf  (0xae1e508d)
    Type: storage.FileType
    """
    CONSTRUCTOR_ID = 0xae1e508d
    QUALNAME = 'storage.filePdf'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class FileMp3(TLObject):
    """
    TL: storage.fileMp3  (0x528a0677)
    Type: storage.FileType
    """
    CONSTRUCTOR_ID = 0x528a0677
    QUALNAME = 'storage.fileMp3'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class FileMov(TLObject):
    """
    TL: storage.fileMov  (0x4b09ebbc)
    Type: storage.FileType
    """
    CONSTRUCTOR_ID = 0x4b09ebbc
    QUALNAME = 'storage.fileMov'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class FileMp4(TLObject):
    """
    TL: storage.fileMp4  (0xb3cea0e4)
    Type: storage.FileType
    """
    CONSTRUCTOR_ID = 0xb3cea0e4
    QUALNAME = 'storage.fileMp4'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class FileWebp(TLObject):
    """
    TL: storage.fileWebp  (0x1081464c)
    Type: storage.FileType
    """
    CONSTRUCTOR_ID = 0x1081464c
    QUALNAME = 'storage.fileWebp'
    _PARAMS = (
    )

    def __init__(self):
        pass
