"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, register


@register
class Photos(TLObject):
    """
    TL: photos.photos  (0x8dca6aa5)
    Type: photos.Photos

    photos: Vector<Photo>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x8dca6aa5
    QUALNAME = 'photos.photos'
    _PARAMS = (
        ('photos', 'photos', 'Vector<Photo>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, photos: list, users: list):
        self.photos = photos
        self.users = users


@register
class PhotosSlice(TLObject):
    """
    TL: photos.photosSlice  (0x15051f54)
    Type: photos.Photos

    count: int
    photos: Vector<Photo>
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x15051f54
    QUALNAME = 'photos.photosSlice'
    _PARAMS = (
        ('count', 'count', 'int'),
        ('photos', 'photos', 'Vector<Photo>'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, count: int, photos: list, users: list):
        self.count = count
        self.photos = photos
        self.users = users


@register
class Photo(TLObject):
    """
    TL: photos.photo  (0x20212ca8)
    Type: photos.Photo

    photo: Photo
    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0x20212ca8
    QUALNAME = 'photos.photo'
    _PARAMS = (
        ('photo', 'photo', 'Photo'),
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, photo: 'TLObject', users: list):
        self.photo = photo
        self.users = users
