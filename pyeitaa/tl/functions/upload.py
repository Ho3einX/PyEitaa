"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, TLRequest, register
from ...helpers import generate_random_long


@register
class SaveFilePartRequest(TLRequest):
    """
    TL: upload.saveFilePart  (0xb304a621)
    Returns: Bool

    file_id: long
    file_part: int
    bytes: bytes
    peer: flags.0?Peer
    total_file_size: flags.1?long
    """
    CONSTRUCTOR_ID = 0xb304a621
    QUALNAME = 'upload.saveFilePart'
    _PARAMS = (
        ('file_id', 'file_id', 'long'),
        ('file_part', 'file_part', 'int'),
        ('bytes', 'bytes', 'bytes'),
        ('flags', 'flags', FLAGS_MARK),
        ('peer', 'peer', 'flags.0?Peer'),
        ('total_file_size', 'totalFileSize', 'flags.1?long'),
    )
    _RESULT = 'Bool'

    def __init__(self, file_id: int, file_part: int, bytes: bytes, peer: 'TLObject' = None, total_file_size: int = None):
        self.file_id = file_id
        self.file_part = file_part
        self.bytes = bytes
        self.peer = peer
        self.total_file_size = total_file_size


@register
class GetFileRequest(TLRequest):
    """
    TL: upload.getFile  (0xb15a9afc)
    Returns: upload.File

    precise: flags.0?true
    cdn_supported: flags.1?true
    location: InputFileLocation
    offset: int
    limit: int
    """
    CONSTRUCTOR_ID = 0xb15a9afc
    QUALNAME = 'upload.getFile'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('precise', 'precise', 'flags.0?true'),
        ('cdn_supported', 'cdn_supported', 'flags.1?true'),
        ('location', 'location', 'InputFileLocation'),
        ('offset', 'offset', 'int'),
        ('limit', 'limit', 'int'),
    )
    _RESULT = 'upload.File'

    def __init__(self, location: 'TLObject', offset: int, limit: int, precise: bool = None, cdn_supported: bool = None):
        self.precise = precise
        self.cdn_supported = cdn_supported
        self.location = location
        self.offset = offset
        self.limit = limit


@register
class GetFile2Request(TLRequest):
    """
    TL: upload.getFile2  (0xe3a6cfb5)
    Returns: upload.File

    location: InputFileLocation
    offset: int
    limit: int
    """
    CONSTRUCTOR_ID = 0xe3a6cfb5
    QUALNAME = 'upload.getFile2'
    _PARAMS = (
        ('location', 'location', 'InputFileLocation'),
        ('offset', 'offset', 'int'),
        ('limit', 'limit', 'int'),
    )
    _RESULT = 'upload.File'

    def __init__(self, location: 'TLObject', offset: int, limit: int):
        self.location = location
        self.offset = offset
        self.limit = limit


@register
class SaveBigFilePartRequest(TLRequest):
    """
    TL: upload.saveBigFilePart  (0xde7b673d)
    Returns: Bool

    file_id: long
    file_part: int
    file_total_parts: int
    bytes: bytes
    peer: flags.0?Peer
    total_file_size: flags.1?long
    """
    CONSTRUCTOR_ID = 0xde7b673d
    QUALNAME = 'upload.saveBigFilePart'
    _PARAMS = (
        ('file_id', 'file_id', 'long'),
        ('file_part', 'file_part', 'int'),
        ('file_total_parts', 'file_total_parts', 'int'),
        ('bytes', 'bytes', 'bytes'),
        ('flags', 'flags', FLAGS_MARK),
        ('peer', 'peer', 'flags.0?Peer'),
        ('total_file_size', 'totalFileSize', 'flags.1?long'),
    )
    _RESULT = 'Bool'

    def __init__(self, file_id: int, file_part: int, file_total_parts: int, bytes: bytes, peer: 'TLObject' = None, total_file_size: int = None):
        self.file_id = file_id
        self.file_part = file_part
        self.file_total_parts = file_total_parts
        self.bytes = bytes
        self.peer = peer
        self.total_file_size = total_file_size


@register
class GetWebFileRequest(TLRequest):
    """
    TL: upload.getWebFile  (0x24e6818d)
    Returns: upload.WebFile

    location: InputWebFileLocation
    offset: int
    limit: int
    """
    CONSTRUCTOR_ID = 0x24e6818d
    QUALNAME = 'upload.getWebFile'
    _PARAMS = (
        ('location', 'location', 'InputWebFileLocation'),
        ('offset', 'offset', 'int'),
        ('limit', 'limit', 'int'),
    )
    _RESULT = 'upload.WebFile'

    def __init__(self, location: 'TLObject', offset: int, limit: int):
        self.location = location
        self.offset = offset
        self.limit = limit


@register
class GetCdnFileRequest(TLRequest):
    """
    TL: upload.getCdnFile  (0x2000bcc3)
    Returns: upload.CdnFile

    file_token: bytes
    offset: int
    limit: int
    """
    CONSTRUCTOR_ID = 0x2000bcc3
    QUALNAME = 'upload.getCdnFile'
    _PARAMS = (
        ('file_token', 'file_token', 'bytes'),
        ('offset', 'offset', 'int'),
        ('limit', 'limit', 'int'),
    )
    _RESULT = 'upload.CdnFile'

    def __init__(self, file_token: bytes, offset: int, limit: int):
        self.file_token = file_token
        self.offset = offset
        self.limit = limit


@register
class ReuploadCdnFileRequest(TLRequest):
    """
    TL: upload.reuploadCdnFile  (0x9b2754a8)
    Returns: Vector<FileHash>

    file_token: bytes
    request_token: bytes
    """
    CONSTRUCTOR_ID = 0x9b2754a8
    QUALNAME = 'upload.reuploadCdnFile'
    _PARAMS = (
        ('file_token', 'file_token', 'bytes'),
        ('request_token', 'request_token', 'bytes'),
    )
    _RESULT = 'Vector<FileHash>'

    def __init__(self, file_token: bytes, request_token: bytes):
        self.file_token = file_token
        self.request_token = request_token


@register
class GetCdnFileHashesRequest(TLRequest):
    """
    TL: upload.getCdnFileHashes  (0x4da54231)
    Returns: Vector<FileHash>

    file_token: bytes
    offset: int
    """
    CONSTRUCTOR_ID = 0x4da54231
    QUALNAME = 'upload.getCdnFileHashes'
    _PARAMS = (
        ('file_token', 'file_token', 'bytes'),
        ('offset', 'offset', 'int'),
    )
    _RESULT = 'Vector<FileHash>'

    def __init__(self, file_token: bytes, offset: int):
        self.file_token = file_token
        self.offset = offset


@register
class GetFileHashesRequest(TLRequest):
    """
    TL: upload.getFileHashes  (0xc7025931)
    Returns: Vector<FileHash>

    location: InputFileLocation
    offset: int
    """
    CONSTRUCTOR_ID = 0xc7025931
    QUALNAME = 'upload.getFileHashes'
    _PARAMS = (
        ('location', 'location', 'InputFileLocation'),
        ('offset', 'offset', 'int'),
    )
    _RESULT = 'Vector<FileHash>'

    def __init__(self, location: 'TLObject', offset: int):
        self.location = location
        self.offset = offset
