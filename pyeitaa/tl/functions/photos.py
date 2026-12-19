"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, TLRequest, register
from ...helpers import generate_random_long


@register
class UpdateProfilePhotoRequest(TLRequest):
    """
    TL: photos.updateProfilePhoto  (0x72d4742c)
    Returns: photos.Photo

    id: InputPhoto
    """
    CONSTRUCTOR_ID = 0x72d4742c
    QUALNAME = 'photos.updateProfilePhoto'
    _PARAMS = (
        ('id', 'id', 'InputPhoto'),
    )
    _RESULT = 'photos.Photo'

    def __init__(self, id: 'TLObject'):
        self.id = id


@register
class UploadProfilePhotoRequest(TLRequest):
    """
    TL: photos.uploadProfilePhoto  (0x89f30f69)
    Returns: photos.Photo

    file: flags.0?InputFile
    video: flags.1?InputFile
    video_start_ts: flags.2?double
    """
    CONSTRUCTOR_ID = 0x89f30f69
    QUALNAME = 'photos.uploadProfilePhoto'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('file', 'file', 'flags.0?InputFile'),
        ('video', 'video', 'flags.1?InputFile'),
        ('video_start_ts', 'video_start_ts', 'flags.2?double'),
    )
    _RESULT = 'photos.Photo'

    def __init__(self, file: 'TLObject' = None, video: 'TLObject' = None, video_start_ts: float = None):
        self.file = file
        self.video = video
        self.video_start_ts = video_start_ts


@register
class DeletePhotosRequest(TLRequest):
    """
    TL: photos.deletePhotos  (0x87cf7f2f)
    Returns: Vector<long>

    id: Vector<InputPhoto>
    """
    CONSTRUCTOR_ID = 0x87cf7f2f
    QUALNAME = 'photos.deletePhotos'
    _PARAMS = (
        ('id', 'id', 'Vector<InputPhoto>'),
    )
    _RESULT = 'Vector<long>'

    def __init__(self, id: list):
        self.id = id


@register
class GetUserPhotosRequest(TLRequest):
    """
    TL: photos.getUserPhotos  (0x91cd32a8)
    Returns: photos.Photos

    user_id: InputUser
    offset: int
    max_id: long
    limit: int
    """
    CONSTRUCTOR_ID = 0x91cd32a8
    QUALNAME = 'photos.getUserPhotos'
    _PARAMS = (
        ('user_id', 'user_id', 'InputUser'),
        ('offset', 'offset', 'int'),
        ('max_id', 'max_id', 'long'),
        ('limit', 'limit', 'int'),
    )
    _RESULT = 'photos.Photos'

    def __init__(self, user_id: 'TLObject', offset: int, max_id: int, limit: int):
        self.user_id = user_id
        self.offset = offset
        self.max_id = max_id
        self.limit = limit
