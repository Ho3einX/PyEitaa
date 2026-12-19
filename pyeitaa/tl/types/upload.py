"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, register


@register
class File(TLObject):
    """
    TL: upload.file  (0x096a18d5)
    Type: upload.File

    type: storage.FileType
    mtime: int
    bytes: bytes
    """
    CONSTRUCTOR_ID = 0x096a18d5
    QUALNAME = 'upload.file'
    _PARAMS = (
        ('type', 'type', 'storage.FileType'),
        ('mtime', 'mtime', 'int'),
        ('bytes', 'bytes', 'bytes'),
    )

    def __init__(self, type: 'TLObject', mtime: int, bytes: bytes):
        self.type = type
        self.mtime = mtime
        self.bytes = bytes


@register
class FileCdnRedirect(TLObject):
    """
    TL: upload.fileCdnRedirect  (0xf18cda44)
    Type: upload.File

    dc_id: int
    file_token: bytes
    encryption_key: bytes
    encryption_iv: bytes
    file_hashes: Vector<FileHash>
    """
    CONSTRUCTOR_ID = 0xf18cda44
    QUALNAME = 'upload.fileCdnRedirect'
    _PARAMS = (
        ('dc_id', 'dc_id', 'int'),
        ('file_token', 'file_token', 'bytes'),
        ('encryption_key', 'encryption_key', 'bytes'),
        ('encryption_iv', 'encryption_iv', 'bytes'),
        ('file_hashes', 'file_hashes', 'Vector<FileHash>'),
    )

    def __init__(self, dc_id: int, file_token: bytes, encryption_key: bytes, encryption_iv: bytes, file_hashes: list):
        self.dc_id = dc_id
        self.file_token = file_token
        self.encryption_key = encryption_key
        self.encryption_iv = encryption_iv
        self.file_hashes = file_hashes


@register
class WebFile(TLObject):
    """
    TL: upload.webFile  (0x21e753bc)
    Type: upload.WebFile

    size: int
    mime_type: string
    file_type: storage.FileType
    mtime: int
    bytes: bytes
    """
    CONSTRUCTOR_ID = 0x21e753bc
    QUALNAME = 'upload.webFile'
    _PARAMS = (
        ('size', 'size', 'int'),
        ('mime_type', 'mime_type', 'string'),
        ('file_type', 'file_type', 'storage.FileType'),
        ('mtime', 'mtime', 'int'),
        ('bytes', 'bytes', 'bytes'),
    )

    def __init__(self, size: int, mime_type: str, file_type: 'TLObject', mtime: int, bytes: bytes):
        self.size = size
        self.mime_type = mime_type
        self.file_type = file_type
        self.mtime = mtime
        self.bytes = bytes


@register
class CdnFileReuploadNeeded(TLObject):
    """
    TL: upload.cdnFileReuploadNeeded  (0xeea8e46e)
    Type: upload.CdnFile

    request_token: bytes
    """
    CONSTRUCTOR_ID = 0xeea8e46e
    QUALNAME = 'upload.cdnFileReuploadNeeded'
    _PARAMS = (
        ('request_token', 'request_token', 'bytes'),
    )

    def __init__(self, request_token: bytes):
        self.request_token = request_token


@register
class CdnFile(TLObject):
    """
    TL: upload.cdnFile  (0xa99fca4f)
    Type: upload.CdnFile

    bytes: bytes
    """
    CONSTRUCTOR_ID = 0xa99fca4f
    QUALNAME = 'upload.cdnFile'
    _PARAMS = (
        ('bytes', 'bytes', 'bytes'),
    )

    def __init__(self, bytes: bytes):
        self.bytes = bytes
