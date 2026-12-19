"""Generated from the TL schema (layer 135). Do not edit by hand."""
from ..tlobject import FLAGS_MARK, TLObject, register


@register
class BoolFalse(TLObject):
    """
    TL: boolFalse  (0xbc799737)
    Type: Bool
    """
    CONSTRUCTOR_ID = 0xbc799737
    QUALNAME = 'boolFalse'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class BoolTrue(TLObject):
    """
    TL: boolTrue  (0x997275b5)
    Type: Bool
    """
    CONSTRUCTOR_ID = 0x997275b5
    QUALNAME = 'boolTrue'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class True_(TLObject):
    """
    TL: true  (0x3fedd339)
    Type: True
    """
    CONSTRUCTOR_ID = 0x3fedd339
    QUALNAME = 'true'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class Vector(TLObject):
    """
    TL: vector  (0x1cb5c415)
    Type: Vector t
    """
    CONSTRUCTOR_ID = 0x1cb5c415
    QUALNAME = 'vector'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class Error(TLObject):
    """
    TL: error  (0xc4b9f9bb)
    Type: Error

    code: int
    text: string
    """
    CONSTRUCTOR_ID = 0xc4b9f9bb
    QUALNAME = 'error'
    _PARAMS = (
        ('code', 'code', 'int'),
        ('text', 'text', 'string'),
    )

    def __init__(self, code: int, text: str):
        self.code = code
        self.text = text


@register
class EittaError(TLObject):
    """
    TL: eitta_error  (0xfffffe6c)
    Type: Error

    code: int
    text: string
    """
    CONSTRUCTOR_ID = 0xfffffe6c
    QUALNAME = 'eitta_error'
    _PARAMS = (
        ('code', 'code', 'int'),
        ('text', 'text', 'string'),
    )

    def __init__(self, code: int, text: str):
        self.code = code
        self.text = text


@register
class Null(TLObject):
    """
    TL: null  (0x56730bcc)
    Type: Null
    """
    CONSTRUCTOR_ID = 0x56730bcc
    QUALNAME = 'null'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputPeerEmpty(TLObject):
    """
    TL: inputPeerEmpty  (0x7f3b18ea)
    Type: InputPeer
    """
    CONSTRUCTOR_ID = 0x7f3b18ea
    QUALNAME = 'inputPeerEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputPeerSelf(TLObject):
    """
    TL: inputPeerSelf  (0x7da07ec9)
    Type: InputPeer
    """
    CONSTRUCTOR_ID = 0x7da07ec9
    QUALNAME = 'inputPeerSelf'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputPeerChat(TLObject):
    """
    TL: inputPeerChat  (0x35a95cb9)
    Type: InputPeer

    chat_id: long
    """
    CONSTRUCTOR_ID = 0x35a95cb9
    QUALNAME = 'inputPeerChat'
    _PARAMS = (
        ('chat_id', 'chat_id', 'long'),
    )

    def __init__(self, chat_id: int):
        self.chat_id = chat_id


@register
class InputPeerUser(TLObject):
    """
    TL: inputPeerUser  (0xdde8a54c)
    Type: InputPeer

    user_id: long
    access_hash: long
    """
    CONSTRUCTOR_ID = 0xdde8a54c
    QUALNAME = 'inputPeerUser'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('access_hash', 'access_hash', 'long'),
    )

    def __init__(self, user_id: int, access_hash: int):
        self.user_id = user_id
        self.access_hash = access_hash


@register
class InputPeerChannel(TLObject):
    """
    TL: inputPeerChannel  (0x27bcbbfc)
    Type: InputPeer

    channel_id: long
    access_hash: long
    """
    CONSTRUCTOR_ID = 0x27bcbbfc
    QUALNAME = 'inputPeerChannel'
    _PARAMS = (
        ('channel_id', 'channel_id', 'long'),
        ('access_hash', 'access_hash', 'long'),
    )

    def __init__(self, channel_id: int, access_hash: int):
        self.channel_id = channel_id
        self.access_hash = access_hash


@register
class InputPeerUserFromMessage(TLObject):
    """
    TL: inputPeerUserFromMessage  (0xa87b0a1c)
    Type: InputPeer

    peer: InputPeer
    msg_id: int
    user_id: long
    """
    CONSTRUCTOR_ID = 0xa87b0a1c
    QUALNAME = 'inputPeerUserFromMessage'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('msg_id', 'msg_id', 'int'),
        ('user_id', 'user_id', 'long'),
    )

    def __init__(self, peer: 'TLObject', msg_id: int, user_id: int):
        self.peer = peer
        self.msg_id = msg_id
        self.user_id = user_id


@register
class InputPeerChannelFromMessage(TLObject):
    """
    TL: inputPeerChannelFromMessage  (0xbd2a0840)
    Type: InputPeer

    peer: InputPeer
    msg_id: int
    channel_id: long
    """
    CONSTRUCTOR_ID = 0xbd2a0840
    QUALNAME = 'inputPeerChannelFromMessage'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('msg_id', 'msg_id', 'int'),
        ('channel_id', 'channel_id', 'long'),
    )

    def __init__(self, peer: 'TLObject', msg_id: int, channel_id: int):
        self.peer = peer
        self.msg_id = msg_id
        self.channel_id = channel_id


@register
class InputUserEmpty(TLObject):
    """
    TL: inputUserEmpty  (0xb98886cf)
    Type: InputUser
    """
    CONSTRUCTOR_ID = 0xb98886cf
    QUALNAME = 'inputUserEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputUserSelf(TLObject):
    """
    TL: inputUserSelf  (0xf7c1b13f)
    Type: InputUser
    """
    CONSTRUCTOR_ID = 0xf7c1b13f
    QUALNAME = 'inputUserSelf'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputUser(TLObject):
    """
    TL: inputUser  (0xf21158c6)
    Type: InputUser

    user_id: long
    access_hash: long
    """
    CONSTRUCTOR_ID = 0xf21158c6
    QUALNAME = 'inputUser'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('access_hash', 'access_hash', 'long'),
    )

    def __init__(self, user_id: int, access_hash: int):
        self.user_id = user_id
        self.access_hash = access_hash


@register
class InputUserFromMessage(TLObject):
    """
    TL: inputUserFromMessage  (0x1da448e2)
    Type: InputUser

    peer: InputPeer
    msg_id: int
    user_id: long
    """
    CONSTRUCTOR_ID = 0x1da448e2
    QUALNAME = 'inputUserFromMessage'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('msg_id', 'msg_id', 'int'),
        ('user_id', 'user_id', 'long'),
    )

    def __init__(self, peer: 'TLObject', msg_id: int, user_id: int):
        self.peer = peer
        self.msg_id = msg_id
        self.user_id = user_id


@register
class InputPhoneContact(TLObject):
    """
    TL: inputPhoneContact  (0xf392b7f4)
    Type: InputContact

    client_id: long
    phone: string
    first_name: string
    last_name: string
    """
    CONSTRUCTOR_ID = 0xf392b7f4
    QUALNAME = 'inputPhoneContact'
    _PARAMS = (
        ('client_id', 'client_id', 'long'),
        ('phone', 'phone', 'string'),
        ('first_name', 'first_name', 'string'),
        ('last_name', 'last_name', 'string'),
    )

    def __init__(self, client_id: int, phone: str, first_name: str, last_name: str):
        self.client_id = client_id
        self.phone = phone
        self.first_name = first_name
        self.last_name = last_name


@register
class InputFile(TLObject):
    """
    TL: inputFile  (0xf52ff27f)
    Type: InputFile

    id: long
    parts: int
    name: string
    md5_checksum: string
    """
    CONSTRUCTOR_ID = 0xf52ff27f
    QUALNAME = 'inputFile'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('parts', 'parts', 'int'),
        ('name', 'name', 'string'),
        ('md5_checksum', 'md5_checksum', 'string'),
    )

    def __init__(self, id: int, parts: int, name: str, md5_checksum: str):
        self.id = id
        self.parts = parts
        self.name = name
        self.md5_checksum = md5_checksum


@register
class InputFileBig(TLObject):
    """
    TL: inputFileBig  (0xfa4f0bb5)
    Type: InputFile

    id: long
    parts: int
    name: string
    """
    CONSTRUCTOR_ID = 0xfa4f0bb5
    QUALNAME = 'inputFileBig'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('parts', 'parts', 'int'),
        ('name', 'name', 'string'),
    )

    def __init__(self, id: int, parts: int, name: str):
        self.id = id
        self.parts = parts
        self.name = name


@register
class InputMediaEmpty(TLObject):
    """
    TL: inputMediaEmpty  (0x9664f57f)
    Type: InputMedia
    """
    CONSTRUCTOR_ID = 0x9664f57f
    QUALNAME = 'inputMediaEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputMediaUploadedPhoto(TLObject):
    """
    TL: inputMediaUploadedPhoto  (0x1e287d04)
    Type: InputMedia

    file: InputFile
    stickers: flags.0?Vector<InputDocument>
    ttl_seconds: flags.1?int
    """
    CONSTRUCTOR_ID = 0x1e287d04
    QUALNAME = 'inputMediaUploadedPhoto'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('file', 'file', 'InputFile'),
        ('stickers', 'stickers', 'flags.0?Vector<InputDocument>'),
        ('ttl_seconds', 'ttl_seconds', 'flags.1?int'),
    )

    def __init__(self, file: 'TLObject', stickers: list = None, ttl_seconds: int = None):
        self.file = file
        self.stickers = stickers
        self.ttl_seconds = ttl_seconds


@register
class InputMediaPhoto(TLObject):
    """
    TL: inputMediaPhoto  (0xb3ba0635)
    Type: InputMedia

    id: InputPhoto
    ttl_seconds: flags.0?int
    """
    CONSTRUCTOR_ID = 0xb3ba0635
    QUALNAME = 'inputMediaPhoto'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('id', 'id', 'InputPhoto'),
        ('ttl_seconds', 'ttl_seconds', 'flags.0?int'),
    )

    def __init__(self, id: 'TLObject', ttl_seconds: int = None):
        self.id = id
        self.ttl_seconds = ttl_seconds


@register
class InputMediaGeoPoint(TLObject):
    """
    TL: inputMediaGeoPoint  (0xf9c44144)
    Type: InputMedia

    geo_point: InputGeoPoint
    """
    CONSTRUCTOR_ID = 0xf9c44144
    QUALNAME = 'inputMediaGeoPoint'
    _PARAMS = (
        ('geo_point', 'geo_point', 'InputGeoPoint'),
    )

    def __init__(self, geo_point: 'TLObject'):
        self.geo_point = geo_point


@register
class InputMediaContact(TLObject):
    """
    TL: inputMediaContact  (0xf8ab7dfb)
    Type: InputMedia

    phone_number: string
    first_name: string
    last_name: string
    vcard: string
    """
    CONSTRUCTOR_ID = 0xf8ab7dfb
    QUALNAME = 'inputMediaContact'
    _PARAMS = (
        ('phone_number', 'phone_number', 'string'),
        ('first_name', 'first_name', 'string'),
        ('last_name', 'last_name', 'string'),
        ('vcard', 'vcard', 'string'),
    )

    def __init__(self, phone_number: str, first_name: str, last_name: str, vcard: str):
        self.phone_number = phone_number
        self.first_name = first_name
        self.last_name = last_name
        self.vcard = vcard


@register
class InputMediaUploadedDocument(TLObject):
    """
    TL: inputMediaUploadedDocument  (0x5b38c6c1)
    Type: InputMedia

    nosound_video: flags.3?true
    force_file: flags.4?true
    file: InputFile
    thumb: flags.2?InputFile
    mime_type: string
    attributes: Vector<DocumentAttribute>
    stickers: flags.0?Vector<InputDocument>
    ttl_seconds: flags.1?int
    """
    CONSTRUCTOR_ID = 0x5b38c6c1
    QUALNAME = 'inputMediaUploadedDocument'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('nosound_video', 'nosound_video', 'flags.3?true'),
        ('force_file', 'force_file', 'flags.4?true'),
        ('file', 'file', 'InputFile'),
        ('thumb', 'thumb', 'flags.2?InputFile'),
        ('mime_type', 'mime_type', 'string'),
        ('attributes', 'attributes', 'Vector<DocumentAttribute>'),
        ('stickers', 'stickers', 'flags.0?Vector<InputDocument>'),
        ('ttl_seconds', 'ttl_seconds', 'flags.1?int'),
    )

    def __init__(self, file: 'TLObject', mime_type: str, attributes: list, nosound_video: bool = None, force_file: bool = None, thumb: 'TLObject' = None, stickers: list = None, ttl_seconds: int = None):
        self.nosound_video = nosound_video
        self.force_file = force_file
        self.file = file
        self.thumb = thumb
        self.mime_type = mime_type
        self.attributes = attributes
        self.stickers = stickers
        self.ttl_seconds = ttl_seconds


@register
class InputMediaDocument(TLObject):
    """
    TL: inputMediaDocument  (0x33473058)
    Type: InputMedia

    id: InputDocument
    ttl_seconds: flags.0?int
    query: flags.1?string
    """
    CONSTRUCTOR_ID = 0x33473058
    QUALNAME = 'inputMediaDocument'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('id', 'id', 'InputDocument'),
        ('ttl_seconds', 'ttl_seconds', 'flags.0?int'),
        ('query', 'query', 'flags.1?string'),
    )

    def __init__(self, id: 'TLObject', ttl_seconds: int = None, query: str = None):
        self.id = id
        self.ttl_seconds = ttl_seconds
        self.query = query


@register
class InputMediaVenue(TLObject):
    """
    TL: inputMediaVenue  (0xc13d1c11)
    Type: InputMedia

    geo_point: InputGeoPoint
    title: string
    address: string
    provider: string
    venue_id: string
    venue_type: string
    """
    CONSTRUCTOR_ID = 0xc13d1c11
    QUALNAME = 'inputMediaVenue'
    _PARAMS = (
        ('geo_point', 'geo_point', 'InputGeoPoint'),
        ('title', 'title', 'string'),
        ('address', 'address', 'string'),
        ('provider', 'provider', 'string'),
        ('venue_id', 'venue_id', 'string'),
        ('venue_type', 'venue_type', 'string'),
    )

    def __init__(self, geo_point: 'TLObject', title: str, address: str, provider: str, venue_id: str, venue_type: str):
        self.geo_point = geo_point
        self.title = title
        self.address = address
        self.provider = provider
        self.venue_id = venue_id
        self.venue_type = venue_type


@register
class InputMediaPhotoExternal(TLObject):
    """
    TL: inputMediaPhotoExternal  (0xe5bbfe1a)
    Type: InputMedia

    url: string
    ttl_seconds: flags.0?int
    """
    CONSTRUCTOR_ID = 0xe5bbfe1a
    QUALNAME = 'inputMediaPhotoExternal'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('url', 'url', 'string'),
        ('ttl_seconds', 'ttl_seconds', 'flags.0?int'),
    )

    def __init__(self, url: str, ttl_seconds: int = None):
        self.url = url
        self.ttl_seconds = ttl_seconds


@register
class InputMediaDocumentExternal(TLObject):
    """
    TL: inputMediaDocumentExternal  (0xfb52dc99)
    Type: InputMedia

    url: string
    ttl_seconds: flags.0?int
    """
    CONSTRUCTOR_ID = 0xfb52dc99
    QUALNAME = 'inputMediaDocumentExternal'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('url', 'url', 'string'),
        ('ttl_seconds', 'ttl_seconds', 'flags.0?int'),
    )

    def __init__(self, url: str, ttl_seconds: int = None):
        self.url = url
        self.ttl_seconds = ttl_seconds


@register
class InputMediaGame(TLObject):
    """
    TL: inputMediaGame  (0xd33f43f3)
    Type: InputMedia

    id: InputGame
    """
    CONSTRUCTOR_ID = 0xd33f43f3
    QUALNAME = 'inputMediaGame'
    _PARAMS = (
        ('id', 'id', 'InputGame'),
    )

    def __init__(self, id: 'TLObject'):
        self.id = id


@register
class InputMediaInvoice(TLObject):
    """
    TL: inputMediaInvoice  (0xd9799874)
    Type: InputMedia

    title: string
    description: string
    photo: flags.0?InputWebDocument
    invoice: Invoice
    payload: bytes
    provider: string
    provider_data: DataJSON
    start_param: flags.1?string
    """
    CONSTRUCTOR_ID = 0xd9799874
    QUALNAME = 'inputMediaInvoice'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('title', 'title', 'string'),
        ('description', 'description', 'string'),
        ('photo', 'photo', 'flags.0?InputWebDocument'),
        ('invoice', 'invoice', 'Invoice'),
        ('payload', 'payload', 'bytes'),
        ('provider', 'provider', 'string'),
        ('provider_data', 'provider_data', 'DataJSON'),
        ('start_param', 'start_param', 'flags.1?string'),
    )

    def __init__(self, title: str, description: str, invoice: 'TLObject', payload: bytes, provider: str, provider_data: 'TLObject', photo: 'TLObject' = None, start_param: str = None):
        self.title = title
        self.description = description
        self.photo = photo
        self.invoice = invoice
        self.payload = payload
        self.provider = provider
        self.provider_data = provider_data
        self.start_param = start_param


@register
class InputMediaGeoLive(TLObject):
    """
    TL: inputMediaGeoLive  (0x971fa843)
    Type: InputMedia

    stopped: flags.0?true
    geo_point: InputGeoPoint
    heading: flags.2?int
    period: flags.1?int
    proximity_notification_radius: flags.3?int
    """
    CONSTRUCTOR_ID = 0x971fa843
    QUALNAME = 'inputMediaGeoLive'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('stopped', 'stopped', 'flags.0?true'),
        ('geo_point', 'geo_point', 'InputGeoPoint'),
        ('heading', 'heading', 'flags.2?int'),
        ('period', 'period', 'flags.1?int'),
        ('proximity_notification_radius', 'proximity_notification_radius', 'flags.3?int'),
    )

    def __init__(self, geo_point: 'TLObject', stopped: bool = None, heading: int = None, period: int = None, proximity_notification_radius: int = None):
        self.stopped = stopped
        self.geo_point = geo_point
        self.heading = heading
        self.period = period
        self.proximity_notification_radius = proximity_notification_radius


@register
class InputMediaPoll(TLObject):
    """
    TL: inputMediaPoll  (0x0f94e5f1)
    Type: InputMedia

    poll: Poll
    correct_answers: flags.0?Vector<bytes>
    solution: flags.1?string
    solution_entities: flags.1?Vector<MessageEntity>
    """
    CONSTRUCTOR_ID = 0x0f94e5f1
    QUALNAME = 'inputMediaPoll'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('poll', 'poll', 'Poll'),
        ('correct_answers', 'correct_answers', 'flags.0?Vector<bytes>'),
        ('solution', 'solution', 'flags.1?string'),
        ('solution_entities', 'solution_entities', 'flags.1?Vector<MessageEntity>'),
    )

    def __init__(self, poll: 'TLObject', correct_answers: list = None, solution: str = None, solution_entities: list = None):
        self.poll = poll
        self.correct_answers = correct_answers
        self.solution = solution
        self.solution_entities = solution_entities


@register
class InputMediaDice(TLObject):
    """
    TL: inputMediaDice  (0xe66fbf7b)
    Type: InputMedia

    emoticon: string
    """
    CONSTRUCTOR_ID = 0xe66fbf7b
    QUALNAME = 'inputMediaDice'
    _PARAMS = (
        ('emoticon', 'emoticon', 'string'),
    )

    def __init__(self, emoticon: str):
        self.emoticon = emoticon


@register
class InputChatPhotoEmpty(TLObject):
    """
    TL: inputChatPhotoEmpty  (0x1ca48f57)
    Type: InputChatPhoto
    """
    CONSTRUCTOR_ID = 0x1ca48f57
    QUALNAME = 'inputChatPhotoEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputChatUploadedPhoto(TLObject):
    """
    TL: inputChatUploadedPhoto  (0xc642724e)
    Type: InputChatPhoto

    file: flags.0?InputFile
    video: flags.1?InputFile
    video_start_ts: flags.2?double
    """
    CONSTRUCTOR_ID = 0xc642724e
    QUALNAME = 'inputChatUploadedPhoto'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('file', 'file', 'flags.0?InputFile'),
        ('video', 'video', 'flags.1?InputFile'),
        ('video_start_ts', 'video_start_ts', 'flags.2?double'),
    )

    def __init__(self, file: 'TLObject' = None, video: 'TLObject' = None, video_start_ts: float = None):
        self.file = file
        self.video = video
        self.video_start_ts = video_start_ts


@register
class InputChatPhoto(TLObject):
    """
    TL: inputChatPhoto  (0x8953ad37)
    Type: InputChatPhoto

    id: InputPhoto
    """
    CONSTRUCTOR_ID = 0x8953ad37
    QUALNAME = 'inputChatPhoto'
    _PARAMS = (
        ('id', 'id', 'InputPhoto'),
    )

    def __init__(self, id: 'TLObject'):
        self.id = id


@register
class InputGeoPointEmpty(TLObject):
    """
    TL: inputGeoPointEmpty  (0xe4c123d6)
    Type: InputGeoPoint
    """
    CONSTRUCTOR_ID = 0xe4c123d6
    QUALNAME = 'inputGeoPointEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputGeoPoint(TLObject):
    """
    TL: inputGeoPoint  (0x48222faf)
    Type: InputGeoPoint

    lat: double
    long: double
    accuracy_radius: flags.0?int
    """
    CONSTRUCTOR_ID = 0x48222faf
    QUALNAME = 'inputGeoPoint'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('lat', 'lat', 'double'),
        ('long', 'long', 'double'),
        ('accuracy_radius', 'accuracy_radius', 'flags.0?int'),
    )

    def __init__(self, lat: float, long: float, accuracy_radius: int = None):
        self.lat = lat
        self.long = long
        self.accuracy_radius = accuracy_radius


@register
class InputPhotoEmpty(TLObject):
    """
    TL: inputPhotoEmpty  (0x1cd7bf0d)
    Type: InputPhoto
    """
    CONSTRUCTOR_ID = 0x1cd7bf0d
    QUALNAME = 'inputPhotoEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputPhoto(TLObject):
    """
    TL: inputPhoto  (0x3bb3b94a)
    Type: InputPhoto

    id: long
    access_hash: long
    file_reference: bytes
    """
    CONSTRUCTOR_ID = 0x3bb3b94a
    QUALNAME = 'inputPhoto'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('file_reference', 'file_reference', 'bytes'),
    )

    def __init__(self, id: int, access_hash: int, file_reference: bytes):
        self.id = id
        self.access_hash = access_hash
        self.file_reference = file_reference


@register
class InputFileLocation(TLObject):
    """
    TL: inputFileLocation  (0xdfdaabe1)
    Type: InputFileLocation

    volume_id: long
    local_id: int
    secret: long
    file_reference: bytes
    """
    CONSTRUCTOR_ID = 0xdfdaabe1
    QUALNAME = 'inputFileLocation'
    _PARAMS = (
        ('volume_id', 'volume_id', 'long'),
        ('local_id', 'local_id', 'int'),
        ('secret', 'secret', 'long'),
        ('file_reference', 'file_reference', 'bytes'),
    )

    def __init__(self, volume_id: int, local_id: int, secret: int, file_reference: bytes):
        self.volume_id = volume_id
        self.local_id = local_id
        self.secret = secret
        self.file_reference = file_reference


@register
class InputEncryptedFileLocation(TLObject):
    """
    TL: inputEncryptedFileLocation  (0xf5235d55)
    Type: InputFileLocation

    id: long
    access_hash: long
    """
    CONSTRUCTOR_ID = 0xf5235d55
    QUALNAME = 'inputEncryptedFileLocation'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
    )

    def __init__(self, id: int, access_hash: int):
        self.id = id
        self.access_hash = access_hash


@register
class InputDocumentFileLocation(TLObject):
    """
    TL: inputDocumentFileLocation  (0xbad07584)
    Type: InputFileLocation

    id: long
    access_hash: long
    file_reference: bytes
    thumb_size: string
    """
    CONSTRUCTOR_ID = 0xbad07584
    QUALNAME = 'inputDocumentFileLocation'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('file_reference', 'file_reference', 'bytes'),
        ('thumb_size', 'thumb_size', 'string'),
    )

    def __init__(self, id: int, access_hash: int, file_reference: bytes, thumb_size: str):
        self.id = id
        self.access_hash = access_hash
        self.file_reference = file_reference
        self.thumb_size = thumb_size


@register
class InputSecureFileLocation(TLObject):
    """
    TL: inputSecureFileLocation  (0xcbc7ee28)
    Type: InputFileLocation

    id: long
    access_hash: long
    """
    CONSTRUCTOR_ID = 0xcbc7ee28
    QUALNAME = 'inputSecureFileLocation'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
    )

    def __init__(self, id: int, access_hash: int):
        self.id = id
        self.access_hash = access_hash


@register
class InputTakeoutFileLocation(TLObject):
    """
    TL: inputTakeoutFileLocation  (0x29be5899)
    Type: InputFileLocation
    """
    CONSTRUCTOR_ID = 0x29be5899
    QUALNAME = 'inputTakeoutFileLocation'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputPhotoFileLocation(TLObject):
    """
    TL: inputPhotoFileLocation  (0x40181ffe)
    Type: InputFileLocation

    id: long
    access_hash: long
    file_reference: bytes
    thumb_size: string
    """
    CONSTRUCTOR_ID = 0x40181ffe
    QUALNAME = 'inputPhotoFileLocation'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('file_reference', 'file_reference', 'bytes'),
        ('thumb_size', 'thumb_size', 'string'),
    )

    def __init__(self, id: int, access_hash: int, file_reference: bytes, thumb_size: str):
        self.id = id
        self.access_hash = access_hash
        self.file_reference = file_reference
        self.thumb_size = thumb_size


@register
class InputPhotoLegacyFileLocation(TLObject):
    """
    TL: inputPhotoLegacyFileLocation  (0xd83466f3)
    Type: InputFileLocation

    id: long
    access_hash: long
    file_reference: bytes
    volume_id: long
    local_id: int
    secret: long
    """
    CONSTRUCTOR_ID = 0xd83466f3
    QUALNAME = 'inputPhotoLegacyFileLocation'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('file_reference', 'file_reference', 'bytes'),
        ('volume_id', 'volume_id', 'long'),
        ('local_id', 'local_id', 'int'),
        ('secret', 'secret', 'long'),
    )

    def __init__(self, id: int, access_hash: int, file_reference: bytes, volume_id: int, local_id: int, secret: int):
        self.id = id
        self.access_hash = access_hash
        self.file_reference = file_reference
        self.volume_id = volume_id
        self.local_id = local_id
        self.secret = secret


@register
class InputPeerPhotoFileLocation(TLObject):
    """
    TL: inputPeerPhotoFileLocation  (0x37257e99)
    Type: InputFileLocation

    big: flags.0?true
    peer: InputPeer
    photo_id: long
    volume_id: long
    local_id: int
    """
    CONSTRUCTOR_ID = 0x37257e99
    QUALNAME = 'inputPeerPhotoFileLocation'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('big', 'big', 'flags.0?true'),
        ('peer', 'peer', 'InputPeer'),
        ('photo_id', 'photo_id', 'long'),
        ('volume_id', 'volume_id', 'long'),
        ('local_id', 'local_id', 'int'),
    )

    def __init__(self, peer: 'TLObject', photo_id: int, volume_id: int, local_id: int, big: bool = None):
        self.big = big
        self.peer = peer
        self.photo_id = photo_id
        self.volume_id = volume_id
        self.local_id = local_id


@register
class InputStickerSetThumb(TLObject):
    """
    TL: inputStickerSetThumb  (0x9d84f3db)
    Type: InputFileLocation

    stickerset: InputStickerSet
    thumb_version: int
    """
    CONSTRUCTOR_ID = 0x9d84f3db
    QUALNAME = 'inputStickerSetThumb'
    _PARAMS = (
        ('stickerset', 'stickerset', 'InputStickerSet'),
        ('thumb_version', 'thumb_version', 'int'),
    )

    def __init__(self, stickerset: 'TLObject', thumb_version: int):
        self.stickerset = stickerset
        self.thumb_version = thumb_version


@register
class InputGroupCallStream(TLObject):
    """
    TL: inputGroupCallStream  (0x0598a92a)
    Type: InputFileLocation

    call: InputGroupCall
    time_ms: long
    scale: int
    video_channel: flags.0?int
    video_quality: flags.0?int
    """
    CONSTRUCTOR_ID = 0x0598a92a
    QUALNAME = 'inputGroupCallStream'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('call', 'call', 'InputGroupCall'),
        ('time_ms', 'time_ms', 'long'),
        ('scale', 'scale', 'int'),
        ('video_channel', 'video_channel', 'flags.0?int'),
        ('video_quality', 'video_quality', 'flags.0?int'),
    )

    def __init__(self, call: 'TLObject', time_ms: int, scale: int, video_channel: int = None, video_quality: int = None):
        self.call = call
        self.time_ms = time_ms
        self.scale = scale
        self.video_channel = video_channel
        self.video_quality = video_quality


@register
class PeerUser(TLObject):
    """
    TL: peerUser  (0x59511722)
    Type: Peer

    user_id: long
    """
    CONSTRUCTOR_ID = 0x59511722
    QUALNAME = 'peerUser'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
    )

    def __init__(self, user_id: int):
        self.user_id = user_id


@register
class PeerChat(TLObject):
    """
    TL: peerChat  (0x36c6019a)
    Type: Peer

    chat_id: long
    """
    CONSTRUCTOR_ID = 0x36c6019a
    QUALNAME = 'peerChat'
    _PARAMS = (
        ('chat_id', 'chat_id', 'long'),
    )

    def __init__(self, chat_id: int):
        self.chat_id = chat_id


@register
class PeerChannel(TLObject):
    """
    TL: peerChannel  (0xa2a5371e)
    Type: Peer

    channel_id: long
    """
    CONSTRUCTOR_ID = 0xa2a5371e
    QUALNAME = 'peerChannel'
    _PARAMS = (
        ('channel_id', 'channel_id', 'long'),
    )

    def __init__(self, channel_id: int):
        self.channel_id = channel_id


@register
class UserEmpty(TLObject):
    """
    TL: userEmpty  (0xd3bc4b7a)
    Type: User

    id: long
    """
    CONSTRUCTOR_ID = 0xd3bc4b7a
    QUALNAME = 'userEmpty'
    _PARAMS = (
        ('id', 'id', 'long'),
    )

    def __init__(self, id: int):
        self.id = id


@register
class User(TLObject):
    """
    TL: user  (0xecd26dcb)
    Type: User

    is_self: flags.10?true
    contact: flags.11?true
    mutual_contact: flags.12?true
    deleted: flags.13?true
    bot: flags.14?true
    bot_chat_history: flags.15?true
    bot_nochats: flags.16?true
    verified: flags.17?true
    restricted: flags.18?true
    min: flags.20?true
    bot_inline_geo: flags.21?true
    support: flags.23?true
    scam: flags.24?true
    apply_min_photo: flags.25?true
    fake: flags.26?true
    id: long
    access_hash: flags.0?long
    first_name: flags.1?string
    last_name: flags.2?string
    username: flags.3?string
    phone: flags.4?string
    photo: flags.5?UserProfilePhoto
    status: flags.6?UserStatus
    bot_info_version: flags.14?int
    restriction_reason: flags.18?Vector<RestrictionReason>
    bot_inline_placeholder: flags.19?string
    lang_code: flags.22?string
    mini_app: eFlags.0?true
    badge_name: eFlags.1?string
    badge_red_color: eFlags.2?true
    mini_app_geo: eFlags.4?true
    bot_active_users: flags2.12?int
    """
    CONSTRUCTOR_ID = 0xecd26dcb
    QUALNAME = 'user'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('flags2', 'flags2', FLAGS_MARK),
        ('e_flags', 'eFlags', FLAGS_MARK),
        ('is_self', 'self', 'flags.10?true'),
        ('contact', 'contact', 'flags.11?true'),
        ('mutual_contact', 'mutual_contact', 'flags.12?true'),
        ('deleted', 'deleted', 'flags.13?true'),
        ('bot', 'bot', 'flags.14?true'),
        ('bot_chat_history', 'bot_chat_history', 'flags.15?true'),
        ('bot_nochats', 'bot_nochats', 'flags.16?true'),
        ('verified', 'verified', 'flags.17?true'),
        ('restricted', 'restricted', 'flags.18?true'),
        ('min', 'min', 'flags.20?true'),
        ('bot_inline_geo', 'bot_inline_geo', 'flags.21?true'),
        ('support', 'support', 'flags.23?true'),
        ('scam', 'scam', 'flags.24?true'),
        ('apply_min_photo', 'apply_min_photo', 'flags.25?true'),
        ('fake', 'fake', 'flags.26?true'),
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'flags.0?long'),
        ('first_name', 'first_name', 'flags.1?string'),
        ('last_name', 'last_name', 'flags.2?string'),
        ('username', 'username', 'flags.3?string'),
        ('phone', 'phone', 'flags.4?string'),
        ('photo', 'photo', 'flags.5?UserProfilePhoto'),
        ('status', 'status', 'flags.6?UserStatus'),
        ('bot_info_version', 'bot_info_version', 'flags.14?int'),
        ('restriction_reason', 'restriction_reason', 'flags.18?Vector<RestrictionReason>'),
        ('bot_inline_placeholder', 'bot_inline_placeholder', 'flags.19?string'),
        ('lang_code', 'lang_code', 'flags.22?string'),
        ('mini_app', 'miniApp', 'eFlags.0?true'),
        ('badge_name', 'badge_name', 'eFlags.1?string'),
        ('badge_red_color', 'badge_red_color', 'eFlags.2?true'),
        ('mini_app_geo', 'miniAppGeo', 'eFlags.4?true'),
        ('bot_active_users', 'bot_active_users', 'flags2.12?int'),
    )

    def __init__(self, id: int, is_self: bool = None, contact: bool = None, mutual_contact: bool = None, deleted: bool = None, bot: bool = None, bot_chat_history: bool = None, bot_nochats: bool = None, verified: bool = None, restricted: bool = None, min: bool = None, bot_inline_geo: bool = None, support: bool = None, scam: bool = None, apply_min_photo: bool = None, fake: bool = None, access_hash: int = None, first_name: str = None, last_name: str = None, username: str = None, phone: str = None, photo: 'TLObject' = None, status: 'TLObject' = None, bot_info_version: int = None, restriction_reason: list = None, bot_inline_placeholder: str = None, lang_code: str = None, mini_app: bool = None, badge_name: str = None, badge_red_color: bool = None, mini_app_geo: bool = None, bot_active_users: int = None):
        self.is_self = is_self
        self.contact = contact
        self.mutual_contact = mutual_contact
        self.deleted = deleted
        self.bot = bot
        self.bot_chat_history = bot_chat_history
        self.bot_nochats = bot_nochats
        self.verified = verified
        self.restricted = restricted
        self.min = min
        self.bot_inline_geo = bot_inline_geo
        self.support = support
        self.scam = scam
        self.apply_min_photo = apply_min_photo
        self.fake = fake
        self.id = id
        self.access_hash = access_hash
        self.first_name = first_name
        self.last_name = last_name
        self.username = username
        self.phone = phone
        self.photo = photo
        self.status = status
        self.bot_info_version = bot_info_version
        self.restriction_reason = restriction_reason
        self.bot_inline_placeholder = bot_inline_placeholder
        self.lang_code = lang_code
        self.mini_app = mini_app
        self.badge_name = badge_name
        self.badge_red_color = badge_red_color
        self.mini_app_geo = mini_app_geo
        self.bot_active_users = bot_active_users


@register
class UserProfilePhotoEmpty(TLObject):
    """
    TL: userProfilePhotoEmpty  (0x4f11bae1)
    Type: UserProfilePhoto
    """
    CONSTRUCTOR_ID = 0x4f11bae1
    QUALNAME = 'userProfilePhotoEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class UserProfilePhoto(TLObject):
    """
    TL: userProfilePhoto  (0x69d3ab26)
    Type: UserProfilePhoto

    has_video: flags.0?true
    photo_id: long
    photo_small: FileLocation
    photo_big: FileLocation
    dc_id: int
    """
    CONSTRUCTOR_ID = 0x69d3ab26
    QUALNAME = 'userProfilePhoto'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('has_video', 'has_video', 'flags.0?true'),
        ('photo_id', 'photo_id', 'long'),
        ('photo_small', 'photo_small', 'FileLocation'),
        ('photo_big', 'photo_big', 'FileLocation'),
        ('dc_id', 'dc_id', 'int'),
    )

    def __init__(self, photo_id: int, photo_small: 'TLObject', photo_big: 'TLObject', dc_id: int, has_video: bool = None):
        self.has_video = has_video
        self.photo_id = photo_id
        self.photo_small = photo_small
        self.photo_big = photo_big
        self.dc_id = dc_id


@register
class UserStatusEmpty(TLObject):
    """
    TL: userStatusEmpty  (0x09d05049)
    Type: UserStatus
    """
    CONSTRUCTOR_ID = 0x09d05049
    QUALNAME = 'userStatusEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class UserStatusOnline(TLObject):
    """
    TL: userStatusOnline  (0xedb93949)
    Type: UserStatus

    expires: int
    """
    CONSTRUCTOR_ID = 0xedb93949
    QUALNAME = 'userStatusOnline'
    _PARAMS = (
        ('expires', 'expires', 'int'),
    )

    def __init__(self, expires: int):
        self.expires = expires


@register
class UserStatusOffline(TLObject):
    """
    TL: userStatusOffline  (0x008c703f)
    Type: UserStatus

    was_online: int
    """
    CONSTRUCTOR_ID = 0x008c703f
    QUALNAME = 'userStatusOffline'
    _PARAMS = (
        ('was_online', 'was_online', 'int'),
    )

    def __init__(self, was_online: int):
        self.was_online = was_online


@register
class UserStatusRecently(TLObject):
    """
    TL: userStatusRecently  (0xe26f42f1)
    Type: UserStatus
    """
    CONSTRUCTOR_ID = 0xe26f42f1
    QUALNAME = 'userStatusRecently'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class UserStatusLastWeek(TLObject):
    """
    TL: userStatusLastWeek  (0x07bf09fc)
    Type: UserStatus
    """
    CONSTRUCTOR_ID = 0x07bf09fc
    QUALNAME = 'userStatusLastWeek'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class UserStatusLastMonth(TLObject):
    """
    TL: userStatusLastMonth  (0x77ebc742)
    Type: UserStatus
    """
    CONSTRUCTOR_ID = 0x77ebc742
    QUALNAME = 'userStatusLastMonth'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class ChatEmpty(TLObject):
    """
    TL: chatEmpty  (0x29562865)
    Type: Chat

    id: long
    """
    CONSTRUCTOR_ID = 0x29562865
    QUALNAME = 'chatEmpty'
    _PARAMS = (
        ('id', 'id', 'long'),
    )

    def __init__(self, id: int):
        self.id = id


@register
class Chat(TLObject):
    """
    TL: chat  (0x41cbf256)
    Type: Chat

    creator: flags.0?true
    kicked: flags.1?true
    left: flags.2?true
    deactivated: flags.5?true
    call_active: flags.23?true
    call_not_empty: flags.24?true
    noforwards: flags.25?true
    id: long
    title: string
    photo: ChatPhoto
    participants_count: int
    date: int
    version: int
    migrated_to: flags.6?InputChannel
    admin_rights: flags.14?ChatAdminRights
    default_banned_rights: flags.18?ChatBannedRights
    """
    CONSTRUCTOR_ID = 0x41cbf256
    QUALNAME = 'chat'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('creator', 'creator', 'flags.0?true'),
        ('kicked', 'kicked', 'flags.1?true'),
        ('left', 'left', 'flags.2?true'),
        ('deactivated', 'deactivated', 'flags.5?true'),
        ('call_active', 'call_active', 'flags.23?true'),
        ('call_not_empty', 'call_not_empty', 'flags.24?true'),
        ('noforwards', 'noforwards', 'flags.25?true'),
        ('id', 'id', 'long'),
        ('title', 'title', 'string'),
        ('photo', 'photo', 'ChatPhoto'),
        ('participants_count', 'participants_count', 'int'),
        ('date', 'date', 'int'),
        ('version', 'version', 'int'),
        ('migrated_to', 'migrated_to', 'flags.6?InputChannel'),
        ('admin_rights', 'admin_rights', 'flags.14?ChatAdminRights'),
        ('default_banned_rights', 'default_banned_rights', 'flags.18?ChatBannedRights'),
    )

    def __init__(self, id: int, title: str, photo: 'TLObject', participants_count: int, date: int, version: int, creator: bool = None, kicked: bool = None, left: bool = None, deactivated: bool = None, call_active: bool = None, call_not_empty: bool = None, noforwards: bool = None, migrated_to: 'TLObject' = None, admin_rights: 'TLObject' = None, default_banned_rights: 'TLObject' = None):
        self.creator = creator
        self.kicked = kicked
        self.left = left
        self.deactivated = deactivated
        self.call_active = call_active
        self.call_not_empty = call_not_empty
        self.noforwards = noforwards
        self.id = id
        self.title = title
        self.photo = photo
        self.participants_count = participants_count
        self.date = date
        self.version = version
        self.migrated_to = migrated_to
        self.admin_rights = admin_rights
        self.default_banned_rights = default_banned_rights


@register
class ChatForbidden(TLObject):
    """
    TL: chatForbidden  (0x6592a1a7)
    Type: Chat

    id: long
    title: string
    """
    CONSTRUCTOR_ID = 0x6592a1a7
    QUALNAME = 'chatForbidden'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('title', 'title', 'string'),
    )

    def __init__(self, id: int, title: str):
        self.id = id
        self.title = title


@register
class Channel(TLObject):
    """
    TL: channel  (0x8261ac61)
    Type: Chat

    creator: flags.0?true
    left: flags.2?true
    broadcast: flags.5?true
    verified: flags.7?true
    megagroup: flags.8?true
    restricted: flags.9?true
    signatures: flags.11?true
    min: flags.12?true
    scam: flags.19?true
    has_link: flags.20?true
    has_geo: flags.21?true
    slowmode_enabled: flags.22?true
    call_active: flags.23?true
    call_not_empty: flags.24?true
    fake: flags.25?true
    gigagroup: flags.26?true
    noforwards: flags.27?true
    id: long
    access_hash: flags.13?long
    title: string
    username: flags.6?string
    photo: ChatPhoto
    date: int
    restriction_reason: flags.9?Vector<RestrictionReason>
    admin_rights: flags.14?ChatAdminRights
    banned_rights: flags.15?ChatBannedRights
    default_banned_rights: flags.18?ChatBannedRights
    participants_count: flags.17?int
    live_msg_id: flags.29?int
    """
    CONSTRUCTOR_ID = 0x8261ac61
    QUALNAME = 'channel'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('creator', 'creator', 'flags.0?true'),
        ('left', 'left', 'flags.2?true'),
        ('broadcast', 'broadcast', 'flags.5?true'),
        ('verified', 'verified', 'flags.7?true'),
        ('megagroup', 'megagroup', 'flags.8?true'),
        ('restricted', 'restricted', 'flags.9?true'),
        ('signatures', 'signatures', 'flags.11?true'),
        ('min', 'min', 'flags.12?true'),
        ('scam', 'scam', 'flags.19?true'),
        ('has_link', 'has_link', 'flags.20?true'),
        ('has_geo', 'has_geo', 'flags.21?true'),
        ('slowmode_enabled', 'slowmode_enabled', 'flags.22?true'),
        ('call_active', 'call_active', 'flags.23?true'),
        ('call_not_empty', 'call_not_empty', 'flags.24?true'),
        ('fake', 'fake', 'flags.25?true'),
        ('gigagroup', 'gigagroup', 'flags.26?true'),
        ('noforwards', 'noforwards', 'flags.27?true'),
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'flags.13?long'),
        ('title', 'title', 'string'),
        ('username', 'username', 'flags.6?string'),
        ('photo', 'photo', 'ChatPhoto'),
        ('date', 'date', 'int'),
        ('restriction_reason', 'restriction_reason', 'flags.9?Vector<RestrictionReason>'),
        ('admin_rights', 'admin_rights', 'flags.14?ChatAdminRights'),
        ('banned_rights', 'banned_rights', 'flags.15?ChatBannedRights'),
        ('default_banned_rights', 'default_banned_rights', 'flags.18?ChatBannedRights'),
        ('participants_count', 'participants_count', 'flags.17?int'),
        ('live_msg_id', 'live_msg_id', 'flags.29?int'),
    )

    def __init__(self, id: int, title: str, photo: 'TLObject', date: int, creator: bool = None, left: bool = None, broadcast: bool = None, verified: bool = None, megagroup: bool = None, restricted: bool = None, signatures: bool = None, min: bool = None, scam: bool = None, has_link: bool = None, has_geo: bool = None, slowmode_enabled: bool = None, call_active: bool = None, call_not_empty: bool = None, fake: bool = None, gigagroup: bool = None, noforwards: bool = None, access_hash: int = None, username: str = None, restriction_reason: list = None, admin_rights: 'TLObject' = None, banned_rights: 'TLObject' = None, default_banned_rights: 'TLObject' = None, participants_count: int = None, live_msg_id: int = None):
        self.creator = creator
        self.left = left
        self.broadcast = broadcast
        self.verified = verified
        self.megagroup = megagroup
        self.restricted = restricted
        self.signatures = signatures
        self.min = min
        self.scam = scam
        self.has_link = has_link
        self.has_geo = has_geo
        self.slowmode_enabled = slowmode_enabled
        self.call_active = call_active
        self.call_not_empty = call_not_empty
        self.fake = fake
        self.gigagroup = gigagroup
        self.noforwards = noforwards
        self.id = id
        self.access_hash = access_hash
        self.title = title
        self.username = username
        self.photo = photo
        self.date = date
        self.restriction_reason = restriction_reason
        self.admin_rights = admin_rights
        self.banned_rights = banned_rights
        self.default_banned_rights = default_banned_rights
        self.participants_count = participants_count
        self.live_msg_id = live_msg_id


@register
class ChannelForbidden(TLObject):
    """
    TL: channelForbidden  (0x17d493d5)
    Type: Chat

    broadcast: flags.5?true
    megagroup: flags.8?true
    id: long
    access_hash: long
    title: string
    until_date: flags.16?int
    """
    CONSTRUCTOR_ID = 0x17d493d5
    QUALNAME = 'channelForbidden'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('broadcast', 'broadcast', 'flags.5?true'),
        ('megagroup', 'megagroup', 'flags.8?true'),
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('title', 'title', 'string'),
        ('until_date', 'until_date', 'flags.16?int'),
    )

    def __init__(self, id: int, access_hash: int, title: str, broadcast: bool = None, megagroup: bool = None, until_date: int = None):
        self.broadcast = broadcast
        self.megagroup = megagroup
        self.id = id
        self.access_hash = access_hash
        self.title = title
        self.until_date = until_date


@register
class ChatFull(TLObject):
    """
    TL: chatFull  (0x4dbdc099)
    Type: ChatFull

    can_set_username: flags.7?true
    has_scheduled: flags.8?true
    id: long
    about: string
    participants: ChatParticipants
    chat_photo: flags.2?Photo
    notify_settings: PeerNotifySettings
    exported_invite: flags.13?ExportedChatInvite
    bot_info: flags.3?Vector<BotInfo>
    pinned_msg_id: flags.6?int
    folder_id: flags.11?int
    call: flags.12?InputGroupCall
    ttl_period: flags.14?int
    groupcall_default_join_as: flags.15?Peer
    theme_emoticon: flags.16?string
    """
    CONSTRUCTOR_ID = 0x4dbdc099
    QUALNAME = 'chatFull'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('can_set_username', 'can_set_username', 'flags.7?true'),
        ('has_scheduled', 'has_scheduled', 'flags.8?true'),
        ('id', 'id', 'long'),
        ('about', 'about', 'string'),
        ('participants', 'participants', 'ChatParticipants'),
        ('chat_photo', 'chat_photo', 'flags.2?Photo'),
        ('notify_settings', 'notify_settings', 'PeerNotifySettings'),
        ('exported_invite', 'exported_invite', 'flags.13?ExportedChatInvite'),
        ('bot_info', 'bot_info', 'flags.3?Vector<BotInfo>'),
        ('pinned_msg_id', 'pinned_msg_id', 'flags.6?int'),
        ('folder_id', 'folder_id', 'flags.11?int'),
        ('call', 'call', 'flags.12?InputGroupCall'),
        ('ttl_period', 'ttl_period', 'flags.14?int'),
        ('groupcall_default_join_as', 'groupcall_default_join_as', 'flags.15?Peer'),
        ('theme_emoticon', 'theme_emoticon', 'flags.16?string'),
    )

    def __init__(self, id: int, about: str, participants: 'TLObject', notify_settings: 'TLObject', can_set_username: bool = None, has_scheduled: bool = None, chat_photo: 'TLObject' = None, exported_invite: 'TLObject' = None, bot_info: list = None, pinned_msg_id: int = None, folder_id: int = None, call: 'TLObject' = None, ttl_period: int = None, groupcall_default_join_as: 'TLObject' = None, theme_emoticon: str = None):
        self.can_set_username = can_set_username
        self.has_scheduled = has_scheduled
        self.id = id
        self.about = about
        self.participants = participants
        self.chat_photo = chat_photo
        self.notify_settings = notify_settings
        self.exported_invite = exported_invite
        self.bot_info = bot_info
        self.pinned_msg_id = pinned_msg_id
        self.folder_id = folder_id
        self.call = call
        self.ttl_period = ttl_period
        self.groupcall_default_join_as = groupcall_default_join_as
        self.theme_emoticon = theme_emoticon


@register
class ChannelFull(TLObject):
    """
    TL: channelFull  (0xe9b27a17)
    Type: ChatFull

    can_view_participants: flags.3?true
    can_set_username: flags.6?true
    can_set_stickers: flags.7?true
    hidden_prehistory: flags.10?true
    can_set_location: flags.16?true
    has_scheduled: flags.19?true
    can_view_stats: flags.20?true
    blocked: flags.22?true
    id: long
    about: string
    participants_count: flags.0?int
    admins_count: flags.1?int
    kicked_count: flags.2?int
    banned_count: flags.2?int
    online_count: flags.13?int
    read_inbox_max_id: int
    read_outbox_max_id: int
    unread_count: int
    chat_photo: Photo
    notify_settings: PeerNotifySettings
    exported_invite: flags.23?ExportedChatInvite
    bot_info: Vector<BotInfo>
    migrated_from_chat_id: flags.4?long
    migrated_from_max_id: flags.4?int
    pinned_msg_id: flags.5?int
    stickerset: flags.8?StickerSet
    available_min_id: flags.9?int
    folder_id: flags.11?int
    linked_chat_id: flags.14?long
    location: flags.15?ChannelLocation
    slowmode_seconds: flags.17?int
    slowmode_next_send_date: flags.18?int
    stats_dc: flags.12?int
    pts: int
    call: flags.21?InputGroupCall
    ttl_period: flags.24?int
    pending_suggestions: flags.25?Vector<string>
    groupcall_default_join_as: flags.26?Peer
    theme_emoticon: flags.27?string
    business_location: flags.28?BusinessLocation
    default_send_as: flags.29?Peer
    """
    CONSTRUCTOR_ID = 0xe9b27a17
    QUALNAME = 'channelFull'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('can_view_participants', 'can_view_participants', 'flags.3?true'),
        ('can_set_username', 'can_set_username', 'flags.6?true'),
        ('can_set_stickers', 'can_set_stickers', 'flags.7?true'),
        ('hidden_prehistory', 'hidden_prehistory', 'flags.10?true'),
        ('can_set_location', 'can_set_location', 'flags.16?true'),
        ('has_scheduled', 'has_scheduled', 'flags.19?true'),
        ('can_view_stats', 'can_view_stats', 'flags.20?true'),
        ('blocked', 'blocked', 'flags.22?true'),
        ('id', 'id', 'long'),
        ('about', 'about', 'string'),
        ('participants_count', 'participants_count', 'flags.0?int'),
        ('admins_count', 'admins_count', 'flags.1?int'),
        ('kicked_count', 'kicked_count', 'flags.2?int'),
        ('banned_count', 'banned_count', 'flags.2?int'),
        ('online_count', 'online_count', 'flags.13?int'),
        ('read_inbox_max_id', 'read_inbox_max_id', 'int'),
        ('read_outbox_max_id', 'read_outbox_max_id', 'int'),
        ('unread_count', 'unread_count', 'int'),
        ('chat_photo', 'chat_photo', 'Photo'),
        ('notify_settings', 'notify_settings', 'PeerNotifySettings'),
        ('exported_invite', 'exported_invite', 'flags.23?ExportedChatInvite'),
        ('bot_info', 'bot_info', 'Vector<BotInfo>'),
        ('migrated_from_chat_id', 'migrated_from_chat_id', 'flags.4?long'),
        ('migrated_from_max_id', 'migrated_from_max_id', 'flags.4?int'),
        ('pinned_msg_id', 'pinned_msg_id', 'flags.5?int'),
        ('stickerset', 'stickerset', 'flags.8?StickerSet'),
        ('available_min_id', 'available_min_id', 'flags.9?int'),
        ('folder_id', 'folder_id', 'flags.11?int'),
        ('linked_chat_id', 'linked_chat_id', 'flags.14?long'),
        ('location', 'location', 'flags.15?ChannelLocation'),
        ('slowmode_seconds', 'slowmode_seconds', 'flags.17?int'),
        ('slowmode_next_send_date', 'slowmode_next_send_date', 'flags.18?int'),
        ('stats_dc', 'stats_dc', 'flags.12?int'),
        ('pts', 'pts', 'int'),
        ('call', 'call', 'flags.21?InputGroupCall'),
        ('ttl_period', 'ttl_period', 'flags.24?int'),
        ('pending_suggestions', 'pending_suggestions', 'flags.25?Vector<string>'),
        ('groupcall_default_join_as', 'groupcall_default_join_as', 'flags.26?Peer'),
        ('theme_emoticon', 'theme_emoticon', 'flags.27?string'),
        ('business_location', 'business_location', 'flags.28?BusinessLocation'),
        ('default_send_as', 'default_send_as', 'flags.29?Peer'),
    )

    def __init__(self, id: int, about: str, read_inbox_max_id: int, read_outbox_max_id: int, unread_count: int, chat_photo: 'TLObject', notify_settings: 'TLObject', bot_info: list, pts: int, can_view_participants: bool = None, can_set_username: bool = None, can_set_stickers: bool = None, hidden_prehistory: bool = None, can_set_location: bool = None, has_scheduled: bool = None, can_view_stats: bool = None, blocked: bool = None, participants_count: int = None, admins_count: int = None, kicked_count: int = None, banned_count: int = None, online_count: int = None, exported_invite: 'TLObject' = None, migrated_from_chat_id: int = None, migrated_from_max_id: int = None, pinned_msg_id: int = None, stickerset: 'TLObject' = None, available_min_id: int = None, folder_id: int = None, linked_chat_id: int = None, location: 'TLObject' = None, slowmode_seconds: int = None, slowmode_next_send_date: int = None, stats_dc: int = None, call: 'TLObject' = None, ttl_period: int = None, pending_suggestions: list = None, groupcall_default_join_as: 'TLObject' = None, theme_emoticon: str = None, business_location: 'TLObject' = None, default_send_as: 'TLObject' = None):
        self.can_view_participants = can_view_participants
        self.can_set_username = can_set_username
        self.can_set_stickers = can_set_stickers
        self.hidden_prehistory = hidden_prehistory
        self.can_set_location = can_set_location
        self.has_scheduled = has_scheduled
        self.can_view_stats = can_view_stats
        self.blocked = blocked
        self.id = id
        self.about = about
        self.participants_count = participants_count
        self.admins_count = admins_count
        self.kicked_count = kicked_count
        self.banned_count = banned_count
        self.online_count = online_count
        self.read_inbox_max_id = read_inbox_max_id
        self.read_outbox_max_id = read_outbox_max_id
        self.unread_count = unread_count
        self.chat_photo = chat_photo
        self.notify_settings = notify_settings
        self.exported_invite = exported_invite
        self.bot_info = bot_info
        self.migrated_from_chat_id = migrated_from_chat_id
        self.migrated_from_max_id = migrated_from_max_id
        self.pinned_msg_id = pinned_msg_id
        self.stickerset = stickerset
        self.available_min_id = available_min_id
        self.folder_id = folder_id
        self.linked_chat_id = linked_chat_id
        self.location = location
        self.slowmode_seconds = slowmode_seconds
        self.slowmode_next_send_date = slowmode_next_send_date
        self.stats_dc = stats_dc
        self.pts = pts
        self.call = call
        self.ttl_period = ttl_period
        self.pending_suggestions = pending_suggestions
        self.groupcall_default_join_as = groupcall_default_join_as
        self.theme_emoticon = theme_emoticon
        self.business_location = business_location
        self.default_send_as = default_send_as


@register
class ChatParticipant(TLObject):
    """
    TL: chatParticipant  (0xc02d4007)
    Type: ChatParticipant

    user_id: long
    inviter_id: long
    date: int
    """
    CONSTRUCTOR_ID = 0xc02d4007
    QUALNAME = 'chatParticipant'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('inviter_id', 'inviter_id', 'long'),
        ('date', 'date', 'int'),
    )

    def __init__(self, user_id: int, inviter_id: int, date: int):
        self.user_id = user_id
        self.inviter_id = inviter_id
        self.date = date


@register
class ChatParticipantCreator(TLObject):
    """
    TL: chatParticipantCreator  (0xe46bcee4)
    Type: ChatParticipant

    user_id: long
    """
    CONSTRUCTOR_ID = 0xe46bcee4
    QUALNAME = 'chatParticipantCreator'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
    )

    def __init__(self, user_id: int):
        self.user_id = user_id


@register
class ChatParticipantAdmin(TLObject):
    """
    TL: chatParticipantAdmin  (0xa0933f5b)
    Type: ChatParticipant

    user_id: long
    inviter_id: long
    date: int
    """
    CONSTRUCTOR_ID = 0xa0933f5b
    QUALNAME = 'chatParticipantAdmin'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('inviter_id', 'inviter_id', 'long'),
        ('date', 'date', 'int'),
    )

    def __init__(self, user_id: int, inviter_id: int, date: int):
        self.user_id = user_id
        self.inviter_id = inviter_id
        self.date = date


@register
class ChatParticipantsForbidden(TLObject):
    """
    TL: chatParticipantsForbidden  (0x8763d3e1)
    Type: ChatParticipants

    chat_id: long
    self_participant: flags.0?ChatParticipant
    """
    CONSTRUCTOR_ID = 0x8763d3e1
    QUALNAME = 'chatParticipantsForbidden'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('chat_id', 'chat_id', 'long'),
        ('self_participant', 'self_participant', 'flags.0?ChatParticipant'),
    )

    def __init__(self, chat_id: int, self_participant: 'TLObject' = None):
        self.chat_id = chat_id
        self.self_participant = self_participant


@register
class ChatParticipants(TLObject):
    """
    TL: chatParticipants  (0x3cbc93f8)
    Type: ChatParticipants

    chat_id: long
    participants: Vector<ChatParticipant>
    version: int
    """
    CONSTRUCTOR_ID = 0x3cbc93f8
    QUALNAME = 'chatParticipants'
    _PARAMS = (
        ('chat_id', 'chat_id', 'long'),
        ('participants', 'participants', 'Vector<ChatParticipant>'),
        ('version', 'version', 'int'),
    )

    def __init__(self, chat_id: int, participants: list, version: int):
        self.chat_id = chat_id
        self.participants = participants
        self.version = version


@register
class ChatPhotoEmpty(TLObject):
    """
    TL: chatPhotoEmpty  (0x37c1011c)
    Type: ChatPhoto
    """
    CONSTRUCTOR_ID = 0x37c1011c
    QUALNAME = 'chatPhotoEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class ChatPhoto(TLObject):
    """
    TL: chatPhoto  (0xd20b9f3c)
    Type: ChatPhoto

    has_video: flags.0?true
    photo_id: long
    photo_small: FileLocation
    photo_big: FileLocation
    dc_id: int
    """
    CONSTRUCTOR_ID = 0xd20b9f3c
    QUALNAME = 'chatPhoto'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('has_video', 'has_video', 'flags.0?true'),
        ('photo_id', 'photo_id', 'long'),
        ('photo_small', 'photo_small', 'FileLocation'),
        ('photo_big', 'photo_big', 'FileLocation'),
        ('dc_id', 'dc_id', 'int'),
    )

    def __init__(self, photo_id: int, photo_small: 'TLObject', photo_big: 'TLObject', dc_id: int, has_video: bool = None):
        self.has_video = has_video
        self.photo_id = photo_id
        self.photo_small = photo_small
        self.photo_big = photo_big
        self.dc_id = dc_id


@register
class MessageEmpty(TLObject):
    """
    TL: messageEmpty  (0x90a6ca84)
    Type: Message

    id: int
    peer_id: flags.0?Peer
    """
    CONSTRUCTOR_ID = 0x90a6ca84
    QUALNAME = 'messageEmpty'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('id', 'id', 'int'),
        ('peer_id', 'peer_id', 'flags.0?Peer'),
    )

    def __init__(self, id: int, peer_id: 'TLObject' = None):
        self.id = id
        self.peer_id = peer_id


@register
class Message(TLObject):
    """
    TL: message  (0x85d6cbe2)
    Type: Message

    out: flags.1?true
    mentioned: flags.4?true
    media_unread: flags.5?true
    silent: flags.13?true
    post: flags.14?true
    from_scheduled: flags.18?true
    legacy: flags.19?true
    edit_hide: flags.21?true
    pinned: flags.24?true
    id: int
    from_id: flags.8?Peer
    peer_id: Peer
    fwd_from: flags.2?MessageFwdHeader
    via_bot_id: flags.11?long
    reply_to: flags.3?MessageReplyHeader
    date: int
    message: string
    media: flags.9?MessageMedia
    reply_markup: flags.6?ReplyMarkup
    entities: flags.7?Vector<MessageEntity>
    views: flags.10?int
    forwards: flags.10?int
    replies: flags.23?MessageReplies
    edit_date: flags.15?int
    post_author: flags.16?string
    grouped_id: flags.17?long
    restriction_reason: flags.22?Vector<RestrictionReason>
    ttl_period: flags.25?int
    noforwards: flags.26?true
    """
    CONSTRUCTOR_ID = 0x85d6cbe2
    QUALNAME = 'message'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('out', 'out', 'flags.1?true'),
        ('mentioned', 'mentioned', 'flags.4?true'),
        ('media_unread', 'media_unread', 'flags.5?true'),
        ('silent', 'silent', 'flags.13?true'),
        ('post', 'post', 'flags.14?true'),
        ('from_scheduled', 'from_scheduled', 'flags.18?true'),
        ('legacy', 'legacy', 'flags.19?true'),
        ('edit_hide', 'edit_hide', 'flags.21?true'),
        ('pinned', 'pinned', 'flags.24?true'),
        ('id', 'id', 'int'),
        ('from_id', 'from_id', 'flags.8?Peer'),
        ('peer_id', 'peer_id', 'Peer'),
        ('fwd_from', 'fwd_from', 'flags.2?MessageFwdHeader'),
        ('via_bot_id', 'via_bot_id', 'flags.11?long'),
        ('reply_to', 'reply_to', 'flags.3?MessageReplyHeader'),
        ('date', 'date', 'int'),
        ('message', 'message', 'string'),
        ('media', 'media', 'flags.9?MessageMedia'),
        ('reply_markup', 'reply_markup', 'flags.6?ReplyMarkup'),
        ('entities', 'entities', 'flags.7?Vector<MessageEntity>'),
        ('views', 'views', 'flags.10?int'),
        ('forwards', 'forwards', 'flags.10?int'),
        ('replies', 'replies', 'flags.23?MessageReplies'),
        ('edit_date', 'edit_date', 'flags.15?int'),
        ('post_author', 'post_author', 'flags.16?string'),
        ('grouped_id', 'grouped_id', 'flags.17?long'),
        ('restriction_reason', 'restriction_reason', 'flags.22?Vector<RestrictionReason>'),
        ('ttl_period', 'ttl_period', 'flags.25?int'),
        ('noforwards', 'noforwards', 'flags.26?true'),
    )

    def __init__(self, id: int, peer_id: 'TLObject', date: int, message: str, out: bool = None, mentioned: bool = None, media_unread: bool = None, silent: bool = None, post: bool = None, from_scheduled: bool = None, legacy: bool = None, edit_hide: bool = None, pinned: bool = None, from_id: 'TLObject' = None, fwd_from: 'TLObject' = None, via_bot_id: int = None, reply_to: 'TLObject' = None, media: 'TLObject' = None, reply_markup: 'TLObject' = None, entities: list = None, views: int = None, forwards: int = None, replies: 'TLObject' = None, edit_date: int = None, post_author: str = None, grouped_id: int = None, restriction_reason: list = None, ttl_period: int = None, noforwards: bool = None):
        self.out = out
        self.mentioned = mentioned
        self.media_unread = media_unread
        self.silent = silent
        self.post = post
        self.from_scheduled = from_scheduled
        self.legacy = legacy
        self.edit_hide = edit_hide
        self.pinned = pinned
        self.id = id
        self.from_id = from_id
        self.peer_id = peer_id
        self.fwd_from = fwd_from
        self.via_bot_id = via_bot_id
        self.reply_to = reply_to
        self.date = date
        self.message = message
        self.media = media
        self.reply_markup = reply_markup
        self.entities = entities
        self.views = views
        self.forwards = forwards
        self.replies = replies
        self.edit_date = edit_date
        self.post_author = post_author
        self.grouped_id = grouped_id
        self.restriction_reason = restriction_reason
        self.ttl_period = ttl_period
        self.noforwards = noforwards


@register
class MessageService(TLObject):
    """
    TL: messageService  (0x2b085862)
    Type: Message

    out: flags.1?true
    mentioned: flags.4?true
    media_unread: flags.5?true
    silent: flags.13?true
    post: flags.14?true
    legacy: flags.19?true
    id: int
    from_id: flags.8?Peer
    peer_id: Peer
    reply_to: flags.3?MessageReplyHeader
    date: int
    action: MessageAction
    ttl_period: flags.25?int
    """
    CONSTRUCTOR_ID = 0x2b085862
    QUALNAME = 'messageService'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('out', 'out', 'flags.1?true'),
        ('mentioned', 'mentioned', 'flags.4?true'),
        ('media_unread', 'media_unread', 'flags.5?true'),
        ('silent', 'silent', 'flags.13?true'),
        ('post', 'post', 'flags.14?true'),
        ('legacy', 'legacy', 'flags.19?true'),
        ('id', 'id', 'int'),
        ('from_id', 'from_id', 'flags.8?Peer'),
        ('peer_id', 'peer_id', 'Peer'),
        ('reply_to', 'reply_to', 'flags.3?MessageReplyHeader'),
        ('date', 'date', 'int'),
        ('action', 'action', 'MessageAction'),
        ('ttl_period', 'ttl_period', 'flags.25?int'),
    )

    def __init__(self, id: int, peer_id: 'TLObject', date: int, action: 'TLObject', out: bool = None, mentioned: bool = None, media_unread: bool = None, silent: bool = None, post: bool = None, legacy: bool = None, from_id: 'TLObject' = None, reply_to: 'TLObject' = None, ttl_period: int = None):
        self.out = out
        self.mentioned = mentioned
        self.media_unread = media_unread
        self.silent = silent
        self.post = post
        self.legacy = legacy
        self.id = id
        self.from_id = from_id
        self.peer_id = peer_id
        self.reply_to = reply_to
        self.date = date
        self.action = action
        self.ttl_period = ttl_period


@register
class MessageMediaEmpty(TLObject):
    """
    TL: messageMediaEmpty  (0x3ded6320)
    Type: MessageMedia
    """
    CONSTRUCTOR_ID = 0x3ded6320
    QUALNAME = 'messageMediaEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class MessageMediaPhoto(TLObject):
    """
    TL: messageMediaPhoto  (0x695150d7)
    Type: MessageMedia

    photo: flags.0?Photo
    ttl_seconds: flags.2?int
    """
    CONSTRUCTOR_ID = 0x695150d7
    QUALNAME = 'messageMediaPhoto'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('photo', 'photo', 'flags.0?Photo'),
        ('ttl_seconds', 'ttl_seconds', 'flags.2?int'),
    )

    def __init__(self, photo: 'TLObject' = None, ttl_seconds: int = None):
        self.photo = photo
        self.ttl_seconds = ttl_seconds


@register
class MessageMediaGeo(TLObject):
    """
    TL: messageMediaGeo  (0x56e0d474)
    Type: MessageMedia

    geo: GeoPoint
    """
    CONSTRUCTOR_ID = 0x56e0d474
    QUALNAME = 'messageMediaGeo'
    _PARAMS = (
        ('geo', 'geo', 'GeoPoint'),
    )

    def __init__(self, geo: 'TLObject'):
        self.geo = geo


@register
class MessageMediaContact(TLObject):
    """
    TL: messageMediaContact  (0x70322949)
    Type: MessageMedia

    phone_number: string
    first_name: string
    last_name: string
    vcard: string
    user_id: long
    """
    CONSTRUCTOR_ID = 0x70322949
    QUALNAME = 'messageMediaContact'
    _PARAMS = (
        ('phone_number', 'phone_number', 'string'),
        ('first_name', 'first_name', 'string'),
        ('last_name', 'last_name', 'string'),
        ('vcard', 'vcard', 'string'),
        ('user_id', 'user_id', 'long'),
    )

    def __init__(self, phone_number: str, first_name: str, last_name: str, vcard: str, user_id: int):
        self.phone_number = phone_number
        self.first_name = first_name
        self.last_name = last_name
        self.vcard = vcard
        self.user_id = user_id


@register
class MessageMediaUnsupported(TLObject):
    """
    TL: messageMediaUnsupported  (0x9f84f49e)
    Type: MessageMedia
    """
    CONSTRUCTOR_ID = 0x9f84f49e
    QUALNAME = 'messageMediaUnsupported'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class MessageMediaDocument(TLObject):
    """
    TL: messageMediaDocument  (0x9cb070d7)
    Type: MessageMedia

    document: flags.0?Document
    ttl_seconds: flags.2?int
    """
    CONSTRUCTOR_ID = 0x9cb070d7
    QUALNAME = 'messageMediaDocument'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('document', 'document', 'flags.0?Document'),
        ('ttl_seconds', 'ttl_seconds', 'flags.2?int'),
    )

    def __init__(self, document: 'TLObject' = None, ttl_seconds: int = None):
        self.document = document
        self.ttl_seconds = ttl_seconds


@register
class MessageMediaWebPage(TLObject):
    """
    TL: messageMediaWebPage  (0xa32dd600)
    Type: MessageMedia

    webpage: WebPage
    """
    CONSTRUCTOR_ID = 0xa32dd600
    QUALNAME = 'messageMediaWebPage'
    _PARAMS = (
        ('webpage', 'webpage', 'WebPage'),
    )

    def __init__(self, webpage: 'TLObject'):
        self.webpage = webpage


@register
class MessageMediaVenue(TLObject):
    """
    TL: messageMediaVenue  (0x2ec0533f)
    Type: MessageMedia

    geo: GeoPoint
    title: string
    address: string
    provider: string
    venue_id: string
    venue_type: string
    """
    CONSTRUCTOR_ID = 0x2ec0533f
    QUALNAME = 'messageMediaVenue'
    _PARAMS = (
        ('geo', 'geo', 'GeoPoint'),
        ('title', 'title', 'string'),
        ('address', 'address', 'string'),
        ('provider', 'provider', 'string'),
        ('venue_id', 'venue_id', 'string'),
        ('venue_type', 'venue_type', 'string'),
    )

    def __init__(self, geo: 'TLObject', title: str, address: str, provider: str, venue_id: str, venue_type: str):
        self.geo = geo
        self.title = title
        self.address = address
        self.provider = provider
        self.venue_id = venue_id
        self.venue_type = venue_type


@register
class MessageMediaGame(TLObject):
    """
    TL: messageMediaGame  (0xfdb19008)
    Type: MessageMedia

    game: Game
    """
    CONSTRUCTOR_ID = 0xfdb19008
    QUALNAME = 'messageMediaGame'
    _PARAMS = (
        ('game', 'game', 'Game'),
    )

    def __init__(self, game: 'TLObject'):
        self.game = game


@register
class MessageMediaInvoice(TLObject):
    """
    TL: messageMediaInvoice  (0x84551347)
    Type: MessageMedia

    shipping_address_requested: flags.1?true
    test: flags.3?true
    title: string
    description: string
    photo: flags.0?WebDocument
    receipt_msg_id: flags.2?int
    currency: string
    total_amount: long
    start_param: string
    """
    CONSTRUCTOR_ID = 0x84551347
    QUALNAME = 'messageMediaInvoice'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('shipping_address_requested', 'shipping_address_requested', 'flags.1?true'),
        ('test', 'test', 'flags.3?true'),
        ('title', 'title', 'string'),
        ('description', 'description', 'string'),
        ('photo', 'photo', 'flags.0?WebDocument'),
        ('receipt_msg_id', 'receipt_msg_id', 'flags.2?int'),
        ('currency', 'currency', 'string'),
        ('total_amount', 'total_amount', 'long'),
        ('start_param', 'start_param', 'string'),
    )

    def __init__(self, title: str, description: str, currency: str, total_amount: int, start_param: str, shipping_address_requested: bool = None, test: bool = None, photo: 'TLObject' = None, receipt_msg_id: int = None):
        self.shipping_address_requested = shipping_address_requested
        self.test = test
        self.title = title
        self.description = description
        self.photo = photo
        self.receipt_msg_id = receipt_msg_id
        self.currency = currency
        self.total_amount = total_amount
        self.start_param = start_param


@register
class MessageMediaGeoLive(TLObject):
    """
    TL: messageMediaGeoLive  (0xb940c666)
    Type: MessageMedia

    geo: GeoPoint
    heading: flags.0?int
    period: int
    proximity_notification_radius: flags.1?int
    """
    CONSTRUCTOR_ID = 0xb940c666
    QUALNAME = 'messageMediaGeoLive'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('geo', 'geo', 'GeoPoint'),
        ('heading', 'heading', 'flags.0?int'),
        ('period', 'period', 'int'),
        ('proximity_notification_radius', 'proximity_notification_radius', 'flags.1?int'),
    )

    def __init__(self, geo: 'TLObject', period: int, heading: int = None, proximity_notification_radius: int = None):
        self.geo = geo
        self.heading = heading
        self.period = period
        self.proximity_notification_radius = proximity_notification_radius


@register
class MessageMediaPoll(TLObject):
    """
    TL: messageMediaPoll  (0x4bd6e798)
    Type: MessageMedia

    poll: Poll
    results: PollResults
    """
    CONSTRUCTOR_ID = 0x4bd6e798
    QUALNAME = 'messageMediaPoll'
    _PARAMS = (
        ('poll', 'poll', 'Poll'),
        ('results', 'results', 'PollResults'),
    )

    def __init__(self, poll: 'TLObject', results: 'TLObject'):
        self.poll = poll
        self.results = results


@register
class MessageMediaDice(TLObject):
    """
    TL: messageMediaDice  (0x3f7ee58b)
    Type: MessageMedia

    value: int
    emoticon: string
    """
    CONSTRUCTOR_ID = 0x3f7ee58b
    QUALNAME = 'messageMediaDice'
    _PARAMS = (
        ('value', 'value', 'int'),
        ('emoticon', 'emoticon', 'string'),
    )

    def __init__(self, value: int, emoticon: str):
        self.value = value
        self.emoticon = emoticon


@register
class MessageActionEmpty(TLObject):
    """
    TL: messageActionEmpty  (0xb6aef7b0)
    Type: MessageAction
    """
    CONSTRUCTOR_ID = 0xb6aef7b0
    QUALNAME = 'messageActionEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class MessageActionChatCreate(TLObject):
    """
    TL: messageActionChatCreate  (0xbd47cbad)
    Type: MessageAction

    title: string
    users: Vector<long>
    """
    CONSTRUCTOR_ID = 0xbd47cbad
    QUALNAME = 'messageActionChatCreate'
    _PARAMS = (
        ('title', 'title', 'string'),
        ('users', 'users', 'Vector<long>'),
    )

    def __init__(self, title: str, users: list):
        self.title = title
        self.users = users


@register
class MessageActionChatEditTitle(TLObject):
    """
    TL: messageActionChatEditTitle  (0xb5a1ce5a)
    Type: MessageAction

    title: string
    """
    CONSTRUCTOR_ID = 0xb5a1ce5a
    QUALNAME = 'messageActionChatEditTitle'
    _PARAMS = (
        ('title', 'title', 'string'),
    )

    def __init__(self, title: str):
        self.title = title


@register
class MessageActionChatEditPhoto(TLObject):
    """
    TL: messageActionChatEditPhoto  (0x7fcb13a8)
    Type: MessageAction

    photo: Photo
    """
    CONSTRUCTOR_ID = 0x7fcb13a8
    QUALNAME = 'messageActionChatEditPhoto'
    _PARAMS = (
        ('photo', 'photo', 'Photo'),
    )

    def __init__(self, photo: 'TLObject'):
        self.photo = photo


@register
class MessageActionChatDeletePhoto(TLObject):
    """
    TL: messageActionChatDeletePhoto  (0x95e3fbef)
    Type: MessageAction
    """
    CONSTRUCTOR_ID = 0x95e3fbef
    QUALNAME = 'messageActionChatDeletePhoto'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class MessageActionChatAddUser(TLObject):
    """
    TL: messageActionChatAddUser  (0x15cefd00)
    Type: MessageAction

    users: Vector<long>
    """
    CONSTRUCTOR_ID = 0x15cefd00
    QUALNAME = 'messageActionChatAddUser'
    _PARAMS = (
        ('users', 'users', 'Vector<long>'),
    )

    def __init__(self, users: list):
        self.users = users


@register
class MessageActionChatDeleteUser(TLObject):
    """
    TL: messageActionChatDeleteUser  (0xa43f30cc)
    Type: MessageAction

    user_id: long
    """
    CONSTRUCTOR_ID = 0xa43f30cc
    QUALNAME = 'messageActionChatDeleteUser'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
    )

    def __init__(self, user_id: int):
        self.user_id = user_id


@register
class MessageActionChatJoinedByLink(TLObject):
    """
    TL: messageActionChatJoinedByLink  (0x031224c3)
    Type: MessageAction

    inviter_id: long
    """
    CONSTRUCTOR_ID = 0x031224c3
    QUALNAME = 'messageActionChatJoinedByLink'
    _PARAMS = (
        ('inviter_id', 'inviter_id', 'long'),
    )

    def __init__(self, inviter_id: int):
        self.inviter_id = inviter_id


@register
class MessageActionChannelCreate(TLObject):
    """
    TL: messageActionChannelCreate  (0x95d2ac92)
    Type: MessageAction

    title: string
    """
    CONSTRUCTOR_ID = 0x95d2ac92
    QUALNAME = 'messageActionChannelCreate'
    _PARAMS = (
        ('title', 'title', 'string'),
    )

    def __init__(self, title: str):
        self.title = title


@register
class MessageActionChatMigrateTo(TLObject):
    """
    TL: messageActionChatMigrateTo  (0xe1037f92)
    Type: MessageAction

    channel_id: long
    """
    CONSTRUCTOR_ID = 0xe1037f92
    QUALNAME = 'messageActionChatMigrateTo'
    _PARAMS = (
        ('channel_id', 'channel_id', 'long'),
    )

    def __init__(self, channel_id: int):
        self.channel_id = channel_id


@register
class MessageActionChannelMigrateFrom(TLObject):
    """
    TL: messageActionChannelMigrateFrom  (0xea3948e9)
    Type: MessageAction

    title: string
    chat_id: long
    """
    CONSTRUCTOR_ID = 0xea3948e9
    QUALNAME = 'messageActionChannelMigrateFrom'
    _PARAMS = (
        ('title', 'title', 'string'),
        ('chat_id', 'chat_id', 'long'),
    )

    def __init__(self, title: str, chat_id: int):
        self.title = title
        self.chat_id = chat_id


@register
class MessageActionPinMessage(TLObject):
    """
    TL: messageActionPinMessage  (0x94bd38ed)
    Type: MessageAction
    """
    CONSTRUCTOR_ID = 0x94bd38ed
    QUALNAME = 'messageActionPinMessage'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class MessageActionHistoryClear(TLObject):
    """
    TL: messageActionHistoryClear  (0x9fbab604)
    Type: MessageAction
    """
    CONSTRUCTOR_ID = 0x9fbab604
    QUALNAME = 'messageActionHistoryClear'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class MessageActionGameScore(TLObject):
    """
    TL: messageActionGameScore  (0x92a72876)
    Type: MessageAction

    game_id: long
    score: int
    """
    CONSTRUCTOR_ID = 0x92a72876
    QUALNAME = 'messageActionGameScore'
    _PARAMS = (
        ('game_id', 'game_id', 'long'),
        ('score', 'score', 'int'),
    )

    def __init__(self, game_id: int, score: int):
        self.game_id = game_id
        self.score = score


@register
class MessageActionPaymentSentMe(TLObject):
    """
    TL: messageActionPaymentSentMe  (0x8f31b327)
    Type: MessageAction

    currency: string
    total_amount: long
    payload: bytes
    info: flags.0?PaymentRequestedInfo
    shipping_option_id: flags.1?string
    charge: PaymentCharge
    """
    CONSTRUCTOR_ID = 0x8f31b327
    QUALNAME = 'messageActionPaymentSentMe'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('currency', 'currency', 'string'),
        ('total_amount', 'total_amount', 'long'),
        ('payload', 'payload', 'bytes'),
        ('info', 'info', 'flags.0?PaymentRequestedInfo'),
        ('shipping_option_id', 'shipping_option_id', 'flags.1?string'),
        ('charge', 'charge', 'PaymentCharge'),
    )

    def __init__(self, currency: str, total_amount: int, payload: bytes, charge: 'TLObject', info: 'TLObject' = None, shipping_option_id: str = None):
        self.currency = currency
        self.total_amount = total_amount
        self.payload = payload
        self.info = info
        self.shipping_option_id = shipping_option_id
        self.charge = charge


@register
class MessageActionPaymentSent(TLObject):
    """
    TL: messageActionPaymentSent  (0x40699cd0)
    Type: MessageAction

    currency: string
    total_amount: long
    """
    CONSTRUCTOR_ID = 0x40699cd0
    QUALNAME = 'messageActionPaymentSent'
    _PARAMS = (
        ('currency', 'currency', 'string'),
        ('total_amount', 'total_amount', 'long'),
    )

    def __init__(self, currency: str, total_amount: int):
        self.currency = currency
        self.total_amount = total_amount


@register
class MessageActionPhoneCall(TLObject):
    """
    TL: messageActionPhoneCall  (0x80e11a7f)
    Type: MessageAction

    video: flags.2?true
    call_id: long
    reason: flags.0?PhoneCallDiscardReason
    duration: flags.1?int
    """
    CONSTRUCTOR_ID = 0x80e11a7f
    QUALNAME = 'messageActionPhoneCall'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('video', 'video', 'flags.2?true'),
        ('call_id', 'call_id', 'long'),
        ('reason', 'reason', 'flags.0?PhoneCallDiscardReason'),
        ('duration', 'duration', 'flags.1?int'),
    )

    def __init__(self, call_id: int, video: bool = None, reason: 'TLObject' = None, duration: int = None):
        self.video = video
        self.call_id = call_id
        self.reason = reason
        self.duration = duration


@register
class MessageActionScreenshotTaken(TLObject):
    """
    TL: messageActionScreenshotTaken  (0x4792929b)
    Type: MessageAction
    """
    CONSTRUCTOR_ID = 0x4792929b
    QUALNAME = 'messageActionScreenshotTaken'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class MessageActionCustomAction(TLObject):
    """
    TL: messageActionCustomAction  (0xfae69f56)
    Type: MessageAction

    message: string
    """
    CONSTRUCTOR_ID = 0xfae69f56
    QUALNAME = 'messageActionCustomAction'
    _PARAMS = (
        ('message', 'message', 'string'),
    )

    def __init__(self, message: str):
        self.message = message


@register
class MessageActionBotAllowed(TLObject):
    """
    TL: messageActionBotAllowed  (0xabe9affe)
    Type: MessageAction

    domain: string
    """
    CONSTRUCTOR_ID = 0xabe9affe
    QUALNAME = 'messageActionBotAllowed'
    _PARAMS = (
        ('domain', 'domain', 'string'),
    )

    def __init__(self, domain: str):
        self.domain = domain


@register
class MessageActionSecureValuesSentMe(TLObject):
    """
    TL: messageActionSecureValuesSentMe  (0x1b287353)
    Type: MessageAction

    values: Vector<SecureValue>
    credentials: SecureCredentialsEncrypted
    """
    CONSTRUCTOR_ID = 0x1b287353
    QUALNAME = 'messageActionSecureValuesSentMe'
    _PARAMS = (
        ('values', 'values', 'Vector<SecureValue>'),
        ('credentials', 'credentials', 'SecureCredentialsEncrypted'),
    )

    def __init__(self, values: list, credentials: 'TLObject'):
        self.values = values
        self.credentials = credentials


@register
class MessageActionSecureValuesSent(TLObject):
    """
    TL: messageActionSecureValuesSent  (0xd95c6154)
    Type: MessageAction

    types: Vector<SecureValueType>
    """
    CONSTRUCTOR_ID = 0xd95c6154
    QUALNAME = 'messageActionSecureValuesSent'
    _PARAMS = (
        ('types', 'types', 'Vector<SecureValueType>'),
    )

    def __init__(self, types: list):
        self.types = types


@register
class MessageActionContactSignUp(TLObject):
    """
    TL: messageActionContactSignUp  (0xf3f25f76)
    Type: MessageAction
    """
    CONSTRUCTOR_ID = 0xf3f25f76
    QUALNAME = 'messageActionContactSignUp'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class MessageActionGeoProximityReached(TLObject):
    """
    TL: messageActionGeoProximityReached  (0x98e0d697)
    Type: MessageAction

    from_id: Peer
    to_id: Peer
    distance: int
    """
    CONSTRUCTOR_ID = 0x98e0d697
    QUALNAME = 'messageActionGeoProximityReached'
    _PARAMS = (
        ('from_id', 'from_id', 'Peer'),
        ('to_id', 'to_id', 'Peer'),
        ('distance', 'distance', 'int'),
    )

    def __init__(self, from_id: 'TLObject', to_id: 'TLObject', distance: int):
        self.from_id = from_id
        self.to_id = to_id
        self.distance = distance


@register
class MessageActionGroupCall(TLObject):
    """
    TL: messageActionGroupCall  (0x7a0d7f42)
    Type: MessageAction

    call: InputGroupCall
    duration: flags.0?int
    """
    CONSTRUCTOR_ID = 0x7a0d7f42
    QUALNAME = 'messageActionGroupCall'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('call', 'call', 'InputGroupCall'),
        ('duration', 'duration', 'flags.0?int'),
    )

    def __init__(self, call: 'TLObject', duration: int = None):
        self.call = call
        self.duration = duration


@register
class MessageActionInviteToGroupCall(TLObject):
    """
    TL: messageActionInviteToGroupCall  (0x502f92f7)
    Type: MessageAction

    call: InputGroupCall
    users: Vector<long>
    """
    CONSTRUCTOR_ID = 0x502f92f7
    QUALNAME = 'messageActionInviteToGroupCall'
    _PARAMS = (
        ('call', 'call', 'InputGroupCall'),
        ('users', 'users', 'Vector<long>'),
    )

    def __init__(self, call: 'TLObject', users: list):
        self.call = call
        self.users = users


@register
class MessageActionSetMessagesTTL(TLObject):
    """
    TL: messageActionSetMessagesTTL  (0xaa1afbfd)
    Type: MessageAction

    period: int
    """
    CONSTRUCTOR_ID = 0xaa1afbfd
    QUALNAME = 'messageActionSetMessagesTTL'
    _PARAMS = (
        ('period', 'period', 'int'),
    )

    def __init__(self, period: int):
        self.period = period


@register
class MessageActionGroupCallScheduled(TLObject):
    """
    TL: messageActionGroupCallScheduled  (0xb3a07661)
    Type: MessageAction

    call: InputGroupCall
    schedule_date: int
    """
    CONSTRUCTOR_ID = 0xb3a07661
    QUALNAME = 'messageActionGroupCallScheduled'
    _PARAMS = (
        ('call', 'call', 'InputGroupCall'),
        ('schedule_date', 'schedule_date', 'int'),
    )

    def __init__(self, call: 'TLObject', schedule_date: int):
        self.call = call
        self.schedule_date = schedule_date


@register
class MessageActionSetChatTheme(TLObject):
    """
    TL: messageActionSetChatTheme  (0xaa786345)
    Type: MessageAction

    emoticon: string
    """
    CONSTRUCTOR_ID = 0xaa786345
    QUALNAME = 'messageActionSetChatTheme'
    _PARAMS = (
        ('emoticon', 'emoticon', 'string'),
    )

    def __init__(self, emoticon: str):
        self.emoticon = emoticon


@register
class Dialog(TLObject):
    """
    TL: dialog  (0x2c171f72)
    Type: Dialog

    pinned: flags.2?true
    unread_mark: flags.3?true
    peer: Peer
    top_message: int
    read_inbox_max_id: int
    read_outbox_max_id: int
    unread_count: int
    unread_mentions_count: int
    notify_settings: PeerNotifySettings
    pts: flags.0?int
    draft: flags.1?DraftMessage
    folder_id: flags.4?int
    """
    CONSTRUCTOR_ID = 0x2c171f72
    QUALNAME = 'dialog'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('pinned', 'pinned', 'flags.2?true'),
        ('unread_mark', 'unread_mark', 'flags.3?true'),
        ('peer', 'peer', 'Peer'),
        ('top_message', 'top_message', 'int'),
        ('read_inbox_max_id', 'read_inbox_max_id', 'int'),
        ('read_outbox_max_id', 'read_outbox_max_id', 'int'),
        ('unread_count', 'unread_count', 'int'),
        ('unread_mentions_count', 'unread_mentions_count', 'int'),
        ('notify_settings', 'notify_settings', 'PeerNotifySettings'),
        ('pts', 'pts', 'flags.0?int'),
        ('draft', 'draft', 'flags.1?DraftMessage'),
        ('folder_id', 'folder_id', 'flags.4?int'),
    )

    def __init__(self, peer: 'TLObject', top_message: int, read_inbox_max_id: int, read_outbox_max_id: int, unread_count: int, unread_mentions_count: int, notify_settings: 'TLObject', pinned: bool = None, unread_mark: bool = None, pts: int = None, draft: 'TLObject' = None, folder_id: int = None):
        self.pinned = pinned
        self.unread_mark = unread_mark
        self.peer = peer
        self.top_message = top_message
        self.read_inbox_max_id = read_inbox_max_id
        self.read_outbox_max_id = read_outbox_max_id
        self.unread_count = unread_count
        self.unread_mentions_count = unread_mentions_count
        self.notify_settings = notify_settings
        self.pts = pts
        self.draft = draft
        self.folder_id = folder_id


@register
class DialogFolder(TLObject):
    """
    TL: dialogFolder  (0x71bd134c)
    Type: Dialog

    pinned: flags.2?true
    folder: Folder
    peer: Peer
    top_message: int
    unread_muted_peers_count: int
    unread_unmuted_peers_count: int
    unread_muted_messages_count: int
    unread_unmuted_messages_count: int
    """
    CONSTRUCTOR_ID = 0x71bd134c
    QUALNAME = 'dialogFolder'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('pinned', 'pinned', 'flags.2?true'),
        ('folder', 'folder', 'Folder'),
        ('peer', 'peer', 'Peer'),
        ('top_message', 'top_message', 'int'),
        ('unread_muted_peers_count', 'unread_muted_peers_count', 'int'),
        ('unread_unmuted_peers_count', 'unread_unmuted_peers_count', 'int'),
        ('unread_muted_messages_count', 'unread_muted_messages_count', 'int'),
        ('unread_unmuted_messages_count', 'unread_unmuted_messages_count', 'int'),
    )

    def __init__(self, folder: 'TLObject', peer: 'TLObject', top_message: int, unread_muted_peers_count: int, unread_unmuted_peers_count: int, unread_muted_messages_count: int, unread_unmuted_messages_count: int, pinned: bool = None):
        self.pinned = pinned
        self.folder = folder
        self.peer = peer
        self.top_message = top_message
        self.unread_muted_peers_count = unread_muted_peers_count
        self.unread_unmuted_peers_count = unread_unmuted_peers_count
        self.unread_muted_messages_count = unread_muted_messages_count
        self.unread_unmuted_messages_count = unread_unmuted_messages_count


@register
class PhotoEmpty(TLObject):
    """
    TL: photoEmpty  (0x2331b22d)
    Type: Photo

    id: long
    """
    CONSTRUCTOR_ID = 0x2331b22d
    QUALNAME = 'photoEmpty'
    _PARAMS = (
        ('id', 'id', 'long'),
    )

    def __init__(self, id: int):
        self.id = id


@register
class Photo(TLObject):
    """
    TL: photo  (0xfb197a65)
    Type: Photo

    has_stickers: flags.0?true
    id: long
    access_hash: long
    file_reference: bytes
    date: int
    sizes: Vector<PhotoSize>
    video_sizes: flags.1?Vector<VideoSize>
    dc_id: int
    """
    CONSTRUCTOR_ID = 0xfb197a65
    QUALNAME = 'photo'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('has_stickers', 'has_stickers', 'flags.0?true'),
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('file_reference', 'file_reference', 'bytes'),
        ('date', 'date', 'int'),
        ('sizes', 'sizes', 'Vector<PhotoSize>'),
        ('video_sizes', 'video_sizes', 'flags.1?Vector<VideoSize>'),
        ('dc_id', 'dc_id', 'int'),
    )

    def __init__(self, id: int, access_hash: int, file_reference: bytes, date: int, sizes: list, dc_id: int, has_stickers: bool = None, video_sizes: list = None):
        self.has_stickers = has_stickers
        self.id = id
        self.access_hash = access_hash
        self.file_reference = file_reference
        self.date = date
        self.sizes = sizes
        self.video_sizes = video_sizes
        self.dc_id = dc_id


@register
class PhotoSizeEmpty(TLObject):
    """
    TL: photoSizeEmpty  (0x0e17e23c)
    Type: PhotoSize

    type: string
    """
    CONSTRUCTOR_ID = 0x0e17e23c
    QUALNAME = 'photoSizeEmpty'
    _PARAMS = (
        ('type', 'type', 'string'),
    )

    def __init__(self, type: str):
        self.type = type


@register
class PhotoSize(TLObject):
    """
    TL: photoSize  (0x75c78e60)
    Type: PhotoSize

    type: string
    w: int
    h: int
    size: int
    """
    CONSTRUCTOR_ID = 0x75c78e60
    QUALNAME = 'photoSize'
    _PARAMS = (
        ('type', 'type', 'string'),
        ('w', 'w', 'int'),
        ('h', 'h', 'int'),
        ('size', 'size', 'int'),
    )

    def __init__(self, type: str, w: int, h: int, size: int):
        self.type = type
        self.w = w
        self.h = h
        self.size = size


@register
class PhotoCachedSize(TLObject):
    """
    TL: photoCachedSize  (0x021e1ad6)
    Type: PhotoSize

    type: string
    w: int
    h: int
    bytes: bytes
    """
    CONSTRUCTOR_ID = 0x021e1ad6
    QUALNAME = 'photoCachedSize'
    _PARAMS = (
        ('type', 'type', 'string'),
        ('w', 'w', 'int'),
        ('h', 'h', 'int'),
        ('bytes', 'bytes', 'bytes'),
    )

    def __init__(self, type: str, w: int, h: int, bytes: bytes):
        self.type = type
        self.w = w
        self.h = h
        self.bytes = bytes


@register
class PhotoStrippedSize(TLObject):
    """
    TL: photoStrippedSize  (0xe0b0bc2e)
    Type: PhotoSize

    type: string
    bytes: bytes
    """
    CONSTRUCTOR_ID = 0xe0b0bc2e
    QUALNAME = 'photoStrippedSize'
    _PARAMS = (
        ('type', 'type', 'string'),
        ('bytes', 'bytes', 'bytes'),
    )

    def __init__(self, type: str, bytes: bytes):
        self.type = type
        self.bytes = bytes


@register
class PhotoSizeProgressive(TLObject):
    """
    TL: photoSizeProgressive  (0xfa3efb95)
    Type: PhotoSize

    type: string
    w: int
    h: int
    sizes: Vector<int>
    """
    CONSTRUCTOR_ID = 0xfa3efb95
    QUALNAME = 'photoSizeProgressive'
    _PARAMS = (
        ('type', 'type', 'string'),
        ('w', 'w', 'int'),
        ('h', 'h', 'int'),
        ('sizes', 'sizes', 'Vector<int>'),
    )

    def __init__(self, type: str, w: int, h: int, sizes: list):
        self.type = type
        self.w = w
        self.h = h
        self.sizes = sizes


@register
class PhotoPathSize(TLObject):
    """
    TL: photoPathSize  (0xd8214d41)
    Type: PhotoSize

    type: string
    bytes: bytes
    """
    CONSTRUCTOR_ID = 0xd8214d41
    QUALNAME = 'photoPathSize'
    _PARAMS = (
        ('type', 'type', 'string'),
        ('bytes', 'bytes', 'bytes'),
    )

    def __init__(self, type: str, bytes: bytes):
        self.type = type
        self.bytes = bytes


@register
class GeoPointEmpty(TLObject):
    """
    TL: geoPointEmpty  (0x1117dd5f)
    Type: GeoPoint
    """
    CONSTRUCTOR_ID = 0x1117dd5f
    QUALNAME = 'geoPointEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class GeoPoint(TLObject):
    """
    TL: geoPoint  (0xb2a2f663)
    Type: GeoPoint

    long: double
    lat: double
    access_hash: long
    accuracy_radius: flags.0?int
    """
    CONSTRUCTOR_ID = 0xb2a2f663
    QUALNAME = 'geoPoint'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('long', 'long', 'double'),
        ('lat', 'lat', 'double'),
        ('access_hash', 'access_hash', 'long'),
        ('accuracy_radius', 'accuracy_radius', 'flags.0?int'),
    )

    def __init__(self, long: float, lat: float, access_hash: int, accuracy_radius: int = None):
        self.long = long
        self.lat = lat
        self.access_hash = access_hash
        self.accuracy_radius = accuracy_radius


@register
class GeoPoint84(TLObject):
    """
    TL: geoPoint_84  (0x2049d70c)
    Type: GeoPoint

    long: double
    lat: double
    """
    CONSTRUCTOR_ID = 0x2049d70c
    QUALNAME = 'geoPoint_84'
    _PARAMS = (
        ('long', 'long', 'double'),
        ('lat', 'lat', 'double'),
    )

    def __init__(self, long: float, lat: float):
        self.long = long
        self.lat = lat


@register
class InputNotifyPeer(TLObject):
    """
    TL: inputNotifyPeer  (0xb8bc5b0c)
    Type: InputNotifyPeer

    peer: InputPeer
    """
    CONSTRUCTOR_ID = 0xb8bc5b0c
    QUALNAME = 'inputNotifyPeer'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
    )

    def __init__(self, peer: 'TLObject'):
        self.peer = peer


@register
class InputNotifyUsers(TLObject):
    """
    TL: inputNotifyUsers  (0x193b4417)
    Type: InputNotifyPeer
    """
    CONSTRUCTOR_ID = 0x193b4417
    QUALNAME = 'inputNotifyUsers'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputNotifyChats(TLObject):
    """
    TL: inputNotifyChats  (0x4a95e84e)
    Type: InputNotifyPeer
    """
    CONSTRUCTOR_ID = 0x4a95e84e
    QUALNAME = 'inputNotifyChats'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputNotifyBroadcasts(TLObject):
    """
    TL: inputNotifyBroadcasts  (0xb1db7c7e)
    Type: InputNotifyPeer
    """
    CONSTRUCTOR_ID = 0xb1db7c7e
    QUALNAME = 'inputNotifyBroadcasts'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputPeerNotifySettings(TLObject):
    """
    TL: inputPeerNotifySettings  (0x9c3d198e)
    Type: InputPeerNotifySettings

    show_previews: flags.0?Bool
    silent: flags.1?Bool
    mute_until: flags.2?int
    sound: flags.3?string
    """
    CONSTRUCTOR_ID = 0x9c3d198e
    QUALNAME = 'inputPeerNotifySettings'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('show_previews', 'show_previews', 'flags.0?Bool'),
        ('silent', 'silent', 'flags.1?Bool'),
        ('mute_until', 'mute_until', 'flags.2?int'),
        ('sound', 'sound', 'flags.3?string'),
    )

    def __init__(self, show_previews: bool = None, silent: bool = None, mute_until: int = None, sound: str = None):
        self.show_previews = show_previews
        self.silent = silent
        self.mute_until = mute_until
        self.sound = sound


@register
class PeerNotifySettings(TLObject):
    """
    TL: peerNotifySettings  (0xaf509d20)
    Type: PeerNotifySettings

    show_previews: flags.0?Bool
    silent: flags.1?Bool
    mute_until: flags.2?int
    sound: flags.3?string
    """
    CONSTRUCTOR_ID = 0xaf509d20
    QUALNAME = 'peerNotifySettings'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('show_previews', 'show_previews', 'flags.0?Bool'),
        ('silent', 'silent', 'flags.1?Bool'),
        ('mute_until', 'mute_until', 'flags.2?int'),
        ('sound', 'sound', 'flags.3?string'),
    )

    def __init__(self, show_previews: bool = None, silent: bool = None, mute_until: int = None, sound: str = None):
        self.show_previews = show_previews
        self.silent = silent
        self.mute_until = mute_until
        self.sound = sound


@register
class PeerSettings(TLObject):
    """
    TL: peerSettings  (0x733f2961)
    Type: PeerSettings

    report_spam: flags.0?true
    add_contact: flags.1?true
    block_contact: flags.2?true
    share_contact: flags.3?true
    need_contacts_exception: flags.4?true
    report_geo: flags.5?true
    autoarchived: flags.7?true
    invite_members: flags.8?true
    geo_distance: flags.6?int
    """
    CONSTRUCTOR_ID = 0x733f2961
    QUALNAME = 'peerSettings'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('report_spam', 'report_spam', 'flags.0?true'),
        ('add_contact', 'add_contact', 'flags.1?true'),
        ('block_contact', 'block_contact', 'flags.2?true'),
        ('share_contact', 'share_contact', 'flags.3?true'),
        ('need_contacts_exception', 'need_contacts_exception', 'flags.4?true'),
        ('report_geo', 'report_geo', 'flags.5?true'),
        ('autoarchived', 'autoarchived', 'flags.7?true'),
        ('invite_members', 'invite_members', 'flags.8?true'),
        ('geo_distance', 'geo_distance', 'flags.6?int'),
    )

    def __init__(self, report_spam: bool = None, add_contact: bool = None, block_contact: bool = None, share_contact: bool = None, need_contacts_exception: bool = None, report_geo: bool = None, autoarchived: bool = None, invite_members: bool = None, geo_distance: int = None):
        self.report_spam = report_spam
        self.add_contact = add_contact
        self.block_contact = block_contact
        self.share_contact = share_contact
        self.need_contacts_exception = need_contacts_exception
        self.report_geo = report_geo
        self.autoarchived = autoarchived
        self.invite_members = invite_members
        self.geo_distance = geo_distance


@register
class WallPaper(TLObject):
    """
    TL: wallPaper  (0xa437c3ed)
    Type: WallPaper

    id: long
    creator: flags.0?true
    default: flags.1?true
    pattern: flags.3?true
    dark: flags.4?true
    access_hash: long
    slug: string
    document: Document
    settings: flags.2?WallPaperSettings
    """
    CONSTRUCTOR_ID = 0xa437c3ed
    QUALNAME = 'wallPaper'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('flags', 'flags', FLAGS_MARK),
        ('creator', 'creator', 'flags.0?true'),
        ('default', 'default', 'flags.1?true'),
        ('pattern', 'pattern', 'flags.3?true'),
        ('dark', 'dark', 'flags.4?true'),
        ('access_hash', 'access_hash', 'long'),
        ('slug', 'slug', 'string'),
        ('document', 'document', 'Document'),
        ('settings', 'settings', 'flags.2?WallPaperSettings'),
    )

    def __init__(self, id: int, access_hash: int, slug: str, document: 'TLObject', creator: bool = None, default: bool = None, pattern: bool = None, dark: bool = None, settings: 'TLObject' = None):
        self.id = id
        self.creator = creator
        self.default = default
        self.pattern = pattern
        self.dark = dark
        self.access_hash = access_hash
        self.slug = slug
        self.document = document
        self.settings = settings


@register
class WallPaperNoFile(TLObject):
    """
    TL: wallPaperNoFile  (0xe0804116)
    Type: WallPaper

    id: long
    default: flags.1?true
    dark: flags.4?true
    settings: flags.2?WallPaperSettings
    """
    CONSTRUCTOR_ID = 0xe0804116
    QUALNAME = 'wallPaperNoFile'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('flags', 'flags', FLAGS_MARK),
        ('default', 'default', 'flags.1?true'),
        ('dark', 'dark', 'flags.4?true'),
        ('settings', 'settings', 'flags.2?WallPaperSettings'),
    )

    def __init__(self, id: int, default: bool = None, dark: bool = None, settings: 'TLObject' = None):
        self.id = id
        self.default = default
        self.dark = dark
        self.settings = settings


@register
class InputReportReasonSpam(TLObject):
    """
    TL: inputReportReasonSpam  (0x58dbcab8)
    Type: ReportReason
    """
    CONSTRUCTOR_ID = 0x58dbcab8
    QUALNAME = 'inputReportReasonSpam'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputReportReasonViolence(TLObject):
    """
    TL: inputReportReasonViolence  (0x1e22c78d)
    Type: ReportReason
    """
    CONSTRUCTOR_ID = 0x1e22c78d
    QUALNAME = 'inputReportReasonViolence'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputReportReasonPornography(TLObject):
    """
    TL: inputReportReasonPornography  (0x2e59d922)
    Type: ReportReason
    """
    CONSTRUCTOR_ID = 0x2e59d922
    QUALNAME = 'inputReportReasonPornography'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputReportReasonChildAbuse(TLObject):
    """
    TL: inputReportReasonChildAbuse  (0xadf44ee3)
    Type: ReportReason
    """
    CONSTRUCTOR_ID = 0xadf44ee3
    QUALNAME = 'inputReportReasonChildAbuse'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputReportReasonOther(TLObject):
    """
    TL: inputReportReasonOther  (0xc1e4a2b1)
    Type: ReportReason
    """
    CONSTRUCTOR_ID = 0xc1e4a2b1
    QUALNAME = 'inputReportReasonOther'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputReportReasonCopyright(TLObject):
    """
    TL: inputReportReasonCopyright  (0x9b89f93a)
    Type: ReportReason
    """
    CONSTRUCTOR_ID = 0x9b89f93a
    QUALNAME = 'inputReportReasonCopyright'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputReportReasonGeoIrrelevant(TLObject):
    """
    TL: inputReportReasonGeoIrrelevant  (0xdbd4feed)
    Type: ReportReason
    """
    CONSTRUCTOR_ID = 0xdbd4feed
    QUALNAME = 'inputReportReasonGeoIrrelevant'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputReportReasonFake(TLObject):
    """
    TL: inputReportReasonFake  (0xf5ddd6e7)
    Type: ReportReason
    """
    CONSTRUCTOR_ID = 0xf5ddd6e7
    QUALNAME = 'inputReportReasonFake'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class UserFull(TLObject):
    """
    TL: userFull  (0xd697ff05)
    Type: UserFull

    blocked: flags.0?true
    phone_calls_available: flags.4?true
    phone_calls_private: flags.5?true
    can_pin_message: flags.7?true
    has_scheduled: flags.12?true
    video_calls_available: flags.13?true
    user: User
    about: flags.1?string
    settings: PeerSettings
    profile_photo: flags.2?Photo
    notify_settings: PeerNotifySettings
    bot_info: flags.3?BotInfo
    pinned_msg_id: flags.6?int
    common_chats_count: int
    folder_id: flags.11?int
    ttl_period: flags.14?int
    theme_emoticon: flags.15?string
    """
    CONSTRUCTOR_ID = 0xd697ff05
    QUALNAME = 'userFull'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('blocked', 'blocked', 'flags.0?true'),
        ('phone_calls_available', 'phone_calls_available', 'flags.4?true'),
        ('phone_calls_private', 'phone_calls_private', 'flags.5?true'),
        ('can_pin_message', 'can_pin_message', 'flags.7?true'),
        ('has_scheduled', 'has_scheduled', 'flags.12?true'),
        ('video_calls_available', 'video_calls_available', 'flags.13?true'),
        ('user', 'user', 'User'),
        ('about', 'about', 'flags.1?string'),
        ('settings', 'settings', 'PeerSettings'),
        ('profile_photo', 'profile_photo', 'flags.2?Photo'),
        ('notify_settings', 'notify_settings', 'PeerNotifySettings'),
        ('bot_info', 'bot_info', 'flags.3?BotInfo'),
        ('pinned_msg_id', 'pinned_msg_id', 'flags.6?int'),
        ('common_chats_count', 'common_chats_count', 'int'),
        ('folder_id', 'folder_id', 'flags.11?int'),
        ('ttl_period', 'ttl_period', 'flags.14?int'),
        ('theme_emoticon', 'theme_emoticon', 'flags.15?string'),
    )

    def __init__(self, user: 'TLObject', settings: 'TLObject', notify_settings: 'TLObject', common_chats_count: int, blocked: bool = None, phone_calls_available: bool = None, phone_calls_private: bool = None, can_pin_message: bool = None, has_scheduled: bool = None, video_calls_available: bool = None, about: str = None, profile_photo: 'TLObject' = None, bot_info: 'TLObject' = None, pinned_msg_id: int = None, folder_id: int = None, ttl_period: int = None, theme_emoticon: str = None):
        self.blocked = blocked
        self.phone_calls_available = phone_calls_available
        self.phone_calls_private = phone_calls_private
        self.can_pin_message = can_pin_message
        self.has_scheduled = has_scheduled
        self.video_calls_available = video_calls_available
        self.user = user
        self.about = about
        self.settings = settings
        self.profile_photo = profile_photo
        self.notify_settings = notify_settings
        self.bot_info = bot_info
        self.pinned_msg_id = pinned_msg_id
        self.common_chats_count = common_chats_count
        self.folder_id = folder_id
        self.ttl_period = ttl_period
        self.theme_emoticon = theme_emoticon


@register
class Contact(TLObject):
    """
    TL: contact  (0x145ade0b)
    Type: Contact

    user_id: long
    mutual: Bool
    """
    CONSTRUCTOR_ID = 0x145ade0b
    QUALNAME = 'contact'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('mutual', 'mutual', 'Bool'),
    )

    def __init__(self, user_id: int, mutual: bool):
        self.user_id = user_id
        self.mutual = mutual


@register
class ImportedContact(TLObject):
    """
    TL: importedContact  (0xc13e3c50)
    Type: ImportedContact

    user_id: long
    client_id: long
    """
    CONSTRUCTOR_ID = 0xc13e3c50
    QUALNAME = 'importedContact'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('client_id', 'client_id', 'long'),
    )

    def __init__(self, user_id: int, client_id: int):
        self.user_id = user_id
        self.client_id = client_id


@register
class ContactStatus(TLObject):
    """
    TL: contactStatus  (0x16d9703b)
    Type: ContactStatus

    user_id: long
    status: UserStatus
    """
    CONSTRUCTOR_ID = 0x16d9703b
    QUALNAME = 'contactStatus'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('status', 'status', 'UserStatus'),
    )

    def __init__(self, user_id: int, status: 'TLObject'):
        self.user_id = user_id
        self.status = status


@register
class InputMessagesFilterEmpty(TLObject):
    """
    TL: inputMessagesFilterEmpty  (0x57e2f66c)
    Type: MessagesFilter
    """
    CONSTRUCTOR_ID = 0x57e2f66c
    QUALNAME = 'inputMessagesFilterEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputMessagesFilterPhotos(TLObject):
    """
    TL: inputMessagesFilterPhotos  (0x9609a51c)
    Type: MessagesFilter
    """
    CONSTRUCTOR_ID = 0x9609a51c
    QUALNAME = 'inputMessagesFilterPhotos'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputMessagesFilterVideo(TLObject):
    """
    TL: inputMessagesFilterVideo  (0x9fc00e65)
    Type: MessagesFilter
    """
    CONSTRUCTOR_ID = 0x9fc00e65
    QUALNAME = 'inputMessagesFilterVideo'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputMessagesFilterPhotoVideo(TLObject):
    """
    TL: inputMessagesFilterPhotoVideo  (0x56e9f0e4)
    Type: MessagesFilter
    """
    CONSTRUCTOR_ID = 0x56e9f0e4
    QUALNAME = 'inputMessagesFilterPhotoVideo'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputMessagesFilterDocument(TLObject):
    """
    TL: inputMessagesFilterDocument  (0x9eddf188)
    Type: MessagesFilter
    """
    CONSTRUCTOR_ID = 0x9eddf188
    QUALNAME = 'inputMessagesFilterDocument'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputMessagesFilterUrl(TLObject):
    """
    TL: inputMessagesFilterUrl  (0x7ef0dd87)
    Type: MessagesFilter
    """
    CONSTRUCTOR_ID = 0x7ef0dd87
    QUALNAME = 'inputMessagesFilterUrl'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputMessagesFilterGif(TLObject):
    """
    TL: inputMessagesFilterGif  (0xffc86587)
    Type: MessagesFilter
    """
    CONSTRUCTOR_ID = 0xffc86587
    QUALNAME = 'inputMessagesFilterGif'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputMessagesFilterVoice(TLObject):
    """
    TL: inputMessagesFilterVoice  (0x50f5c392)
    Type: MessagesFilter
    """
    CONSTRUCTOR_ID = 0x50f5c392
    QUALNAME = 'inputMessagesFilterVoice'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputMessagesFilterMusic(TLObject):
    """
    TL: inputMessagesFilterMusic  (0x3751b49e)
    Type: MessagesFilter
    """
    CONSTRUCTOR_ID = 0x3751b49e
    QUALNAME = 'inputMessagesFilterMusic'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputMessagesFilterChatPhotos(TLObject):
    """
    TL: inputMessagesFilterChatPhotos  (0x3a20ecb8)
    Type: MessagesFilter
    """
    CONSTRUCTOR_ID = 0x3a20ecb8
    QUALNAME = 'inputMessagesFilterChatPhotos'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputMessagesFilterPhoneCalls(TLObject):
    """
    TL: inputMessagesFilterPhoneCalls  (0x80c99768)
    Type: MessagesFilter

    missed: flags.0?true
    """
    CONSTRUCTOR_ID = 0x80c99768
    QUALNAME = 'inputMessagesFilterPhoneCalls'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('missed', 'missed', 'flags.0?true'),
    )

    def __init__(self, missed: bool = None):
        self.missed = missed


@register
class InputMessagesFilterRoundVoice(TLObject):
    """
    TL: inputMessagesFilterRoundVoice  (0x7a7c17a4)
    Type: MessagesFilter
    """
    CONSTRUCTOR_ID = 0x7a7c17a4
    QUALNAME = 'inputMessagesFilterRoundVoice'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputMessagesFilterRoundVideo(TLObject):
    """
    TL: inputMessagesFilterRoundVideo  (0xb549da53)
    Type: MessagesFilter
    """
    CONSTRUCTOR_ID = 0xb549da53
    QUALNAME = 'inputMessagesFilterRoundVideo'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputMessagesFilterMyMentions(TLObject):
    """
    TL: inputMessagesFilterMyMentions  (0xc1f8e69a)
    Type: MessagesFilter
    """
    CONSTRUCTOR_ID = 0xc1f8e69a
    QUALNAME = 'inputMessagesFilterMyMentions'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputMessagesFilterGeo(TLObject):
    """
    TL: inputMessagesFilterGeo  (0xe7026d0d)
    Type: MessagesFilter
    """
    CONSTRUCTOR_ID = 0xe7026d0d
    QUALNAME = 'inputMessagesFilterGeo'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputMessagesFilterContacts(TLObject):
    """
    TL: inputMessagesFilterContacts  (0xe062db83)
    Type: MessagesFilter
    """
    CONSTRUCTOR_ID = 0xe062db83
    QUALNAME = 'inputMessagesFilterContacts'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputMessagesFilterPinned(TLObject):
    """
    TL: inputMessagesFilterPinned  (0x1bb00451)
    Type: MessagesFilter
    """
    CONSTRUCTOR_ID = 0x1bb00451
    QUALNAME = 'inputMessagesFilterPinned'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class UpdateNewMessage(TLObject):
    """
    TL: updateNewMessage  (0x1f2b0afd)
    Type: Update

    message: Message
    pts: int
    pts_count: int
    """
    CONSTRUCTOR_ID = 0x1f2b0afd
    QUALNAME = 'updateNewMessage'
    _PARAMS = (
        ('message', 'message', 'Message'),
        ('pts', 'pts', 'int'),
        ('pts_count', 'pts_count', 'int'),
    )

    def __init__(self, message: 'TLObject', pts: int, pts_count: int):
        self.message = message
        self.pts = pts
        self.pts_count = pts_count


@register
class UpdateMessageID(TLObject):
    """
    TL: updateMessageID  (0x4e90bfd6)
    Type: Update

    id: int
    random_id: long
    """
    CONSTRUCTOR_ID = 0x4e90bfd6
    QUALNAME = 'updateMessageID'
    _PARAMS = (
        ('id', 'id', 'int'),
        ('random_id', 'random_id', 'long'),
    )

    def __init__(self, id: int, random_id: int):
        self.id = id
        self.random_id = random_id


@register
class UpdateDeleteMessages(TLObject):
    """
    TL: updateDeleteMessages  (0xa20db0e5)
    Type: Update

    messages: Vector<int>
    pts: int
    pts_count: int
    """
    CONSTRUCTOR_ID = 0xa20db0e5
    QUALNAME = 'updateDeleteMessages'
    _PARAMS = (
        ('messages', 'messages', 'Vector<int>'),
        ('pts', 'pts', 'int'),
        ('pts_count', 'pts_count', 'int'),
    )

    def __init__(self, messages: list, pts: int, pts_count: int):
        self.messages = messages
        self.pts = pts
        self.pts_count = pts_count


@register
class UpdateUserTyping(TLObject):
    """
    TL: updateUserTyping  (0xc01e857f)
    Type: Update

    user_id: long
    action: SendMessageAction
    """
    CONSTRUCTOR_ID = 0xc01e857f
    QUALNAME = 'updateUserTyping'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('action', 'action', 'SendMessageAction'),
    )

    def __init__(self, user_id: int, action: 'TLObject'):
        self.user_id = user_id
        self.action = action


@register
class UpdateChatUserTyping(TLObject):
    """
    TL: updateChatUserTyping  (0x83487af0)
    Type: Update

    chat_id: long
    from_id: Peer
    action: SendMessageAction
    """
    CONSTRUCTOR_ID = 0x83487af0
    QUALNAME = 'updateChatUserTyping'
    _PARAMS = (
        ('chat_id', 'chat_id', 'long'),
        ('from_id', 'from_id', 'Peer'),
        ('action', 'action', 'SendMessageAction'),
    )

    def __init__(self, chat_id: int, from_id: 'TLObject', action: 'TLObject'):
        self.chat_id = chat_id
        self.from_id = from_id
        self.action = action


@register
class UpdateChatParticipants(TLObject):
    """
    TL: updateChatParticipants  (0x07761198)
    Type: Update

    participants: ChatParticipants
    """
    CONSTRUCTOR_ID = 0x07761198
    QUALNAME = 'updateChatParticipants'
    _PARAMS = (
        ('participants', 'participants', 'ChatParticipants'),
    )

    def __init__(self, participants: 'TLObject'):
        self.participants = participants


@register
class UpdateUserStatus(TLObject):
    """
    TL: updateUserStatus  (0xe5bdf8de)
    Type: Update

    user_id: long
    status: UserStatus
    """
    CONSTRUCTOR_ID = 0xe5bdf8de
    QUALNAME = 'updateUserStatus'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('status', 'status', 'UserStatus'),
    )

    def __init__(self, user_id: int, status: 'TLObject'):
        self.user_id = user_id
        self.status = status


@register
class UpdateUserName(TLObject):
    """
    TL: updateUserName  (0xc3f202e0)
    Type: Update

    user_id: long
    first_name: string
    last_name: string
    username: string
    """
    CONSTRUCTOR_ID = 0xc3f202e0
    QUALNAME = 'updateUserName'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('first_name', 'first_name', 'string'),
        ('last_name', 'last_name', 'string'),
        ('username', 'username', 'string'),
    )

    def __init__(self, user_id: int, first_name: str, last_name: str, username: str):
        self.user_id = user_id
        self.first_name = first_name
        self.last_name = last_name
        self.username = username


@register
class UpdateUserPhoto(TLObject):
    """
    TL: updateUserPhoto  (0xf227868c)
    Type: Update

    user_id: long
    date: int
    photo: UserProfilePhoto
    previous: Bool
    """
    CONSTRUCTOR_ID = 0xf227868c
    QUALNAME = 'updateUserPhoto'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('date', 'date', 'int'),
        ('photo', 'photo', 'UserProfilePhoto'),
        ('previous', 'previous', 'Bool'),
    )

    def __init__(self, user_id: int, date: int, photo: 'TLObject', previous: bool):
        self.user_id = user_id
        self.date = date
        self.photo = photo
        self.previous = previous


@register
class UpdateNewEncryptedMessage(TLObject):
    """
    TL: updateNewEncryptedMessage  (0x12bcbd9a)
    Type: Update

    message: EncryptedMessage
    qts: int
    """
    CONSTRUCTOR_ID = 0x12bcbd9a
    QUALNAME = 'updateNewEncryptedMessage'
    _PARAMS = (
        ('message', 'message', 'EncryptedMessage'),
        ('qts', 'qts', 'int'),
    )

    def __init__(self, message: 'TLObject', qts: int):
        self.message = message
        self.qts = qts


@register
class UpdateEncryptedChatTyping(TLObject):
    """
    TL: updateEncryptedChatTyping  (0x1710f156)
    Type: Update

    chat_id: int
    """
    CONSTRUCTOR_ID = 0x1710f156
    QUALNAME = 'updateEncryptedChatTyping'
    _PARAMS = (
        ('chat_id', 'chat_id', 'int'),
    )

    def __init__(self, chat_id: int):
        self.chat_id = chat_id


@register
class UpdateEncryption(TLObject):
    """
    TL: updateEncryption  (0xb4a2e88d)
    Type: Update

    chat: EncryptedChat
    date: int
    """
    CONSTRUCTOR_ID = 0xb4a2e88d
    QUALNAME = 'updateEncryption'
    _PARAMS = (
        ('chat', 'chat', 'EncryptedChat'),
        ('date', 'date', 'int'),
    )

    def __init__(self, chat: 'TLObject', date: int):
        self.chat = chat
        self.date = date


@register
class UpdateEncryptedMessagesRead(TLObject):
    """
    TL: updateEncryptedMessagesRead  (0x38fe25b7)
    Type: Update

    chat_id: int
    max_date: int
    date: int
    """
    CONSTRUCTOR_ID = 0x38fe25b7
    QUALNAME = 'updateEncryptedMessagesRead'
    _PARAMS = (
        ('chat_id', 'chat_id', 'int'),
        ('max_date', 'max_date', 'int'),
        ('date', 'date', 'int'),
    )

    def __init__(self, chat_id: int, max_date: int, date: int):
        self.chat_id = chat_id
        self.max_date = max_date
        self.date = date


@register
class UpdateChatParticipantAdd(TLObject):
    """
    TL: updateChatParticipantAdd  (0x3dda5451)
    Type: Update

    chat_id: long
    user_id: long
    inviter_id: long
    date: int
    version: int
    """
    CONSTRUCTOR_ID = 0x3dda5451
    QUALNAME = 'updateChatParticipantAdd'
    _PARAMS = (
        ('chat_id', 'chat_id', 'long'),
        ('user_id', 'user_id', 'long'),
        ('inviter_id', 'inviter_id', 'long'),
        ('date', 'date', 'int'),
        ('version', 'version', 'int'),
    )

    def __init__(self, chat_id: int, user_id: int, inviter_id: int, date: int, version: int):
        self.chat_id = chat_id
        self.user_id = user_id
        self.inviter_id = inviter_id
        self.date = date
        self.version = version


@register
class UpdateChatParticipantDelete(TLObject):
    """
    TL: updateChatParticipantDelete  (0xe32f3d77)
    Type: Update

    chat_id: long
    user_id: long
    version: int
    """
    CONSTRUCTOR_ID = 0xe32f3d77
    QUALNAME = 'updateChatParticipantDelete'
    _PARAMS = (
        ('chat_id', 'chat_id', 'long'),
        ('user_id', 'user_id', 'long'),
        ('version', 'version', 'int'),
    )

    def __init__(self, chat_id: int, user_id: int, version: int):
        self.chat_id = chat_id
        self.user_id = user_id
        self.version = version


@register
class UpdateDcOptions(TLObject):
    """
    TL: updateDcOptions  (0x8e5e9873)
    Type: Update

    dc_options: Vector<DcOption>
    """
    CONSTRUCTOR_ID = 0x8e5e9873
    QUALNAME = 'updateDcOptions'
    _PARAMS = (
        ('dc_options', 'dc_options', 'Vector<DcOption>'),
    )

    def __init__(self, dc_options: list):
        self.dc_options = dc_options


@register
class UpdateNotifySettings(TLObject):
    """
    TL: updateNotifySettings  (0xbec268ef)
    Type: Update

    peer: NotifyPeer
    notify_settings: PeerNotifySettings
    """
    CONSTRUCTOR_ID = 0xbec268ef
    QUALNAME = 'updateNotifySettings'
    _PARAMS = (
        ('peer', 'peer', 'NotifyPeer'),
        ('notify_settings', 'notify_settings', 'PeerNotifySettings'),
    )

    def __init__(self, peer: 'TLObject', notify_settings: 'TLObject'):
        self.peer = peer
        self.notify_settings = notify_settings


@register
class UpdateServiceNotification(TLObject):
    """
    TL: updateServiceNotification  (0xebe46819)
    Type: Update

    popup: flags.0?true
    inbox_date: flags.1?int
    type: string
    message: string
    media: MessageMedia
    entities: Vector<MessageEntity>
    """
    CONSTRUCTOR_ID = 0xebe46819
    QUALNAME = 'updateServiceNotification'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('popup', 'popup', 'flags.0?true'),
        ('inbox_date', 'inbox_date', 'flags.1?int'),
        ('type', 'type', 'string'),
        ('message', 'message', 'string'),
        ('media', 'media', 'MessageMedia'),
        ('entities', 'entities', 'Vector<MessageEntity>'),
    )

    def __init__(self, type: str, message: str, media: 'TLObject', entities: list, popup: bool = None, inbox_date: int = None):
        self.popup = popup
        self.inbox_date = inbox_date
        self.type = type
        self.message = message
        self.media = media
        self.entities = entities


@register
class UpdatePrivacy(TLObject):
    """
    TL: updatePrivacy  (0xee3b272a)
    Type: Update

    key: PrivacyKey
    rules: Vector<PrivacyRule>
    """
    CONSTRUCTOR_ID = 0xee3b272a
    QUALNAME = 'updatePrivacy'
    _PARAMS = (
        ('key', 'key', 'PrivacyKey'),
        ('rules', 'rules', 'Vector<PrivacyRule>'),
    )

    def __init__(self, key: 'TLObject', rules: list):
        self.key = key
        self.rules = rules


@register
class UpdateUserPhone(TLObject):
    """
    TL: updateUserPhone  (0x05492a13)
    Type: Update

    user_id: long
    phone: string
    """
    CONSTRUCTOR_ID = 0x05492a13
    QUALNAME = 'updateUserPhone'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('phone', 'phone', 'string'),
    )

    def __init__(self, user_id: int, phone: str):
        self.user_id = user_id
        self.phone = phone


@register
class UpdateReadHistoryInbox(TLObject):
    """
    TL: updateReadHistoryInbox  (0x9c974fdf)
    Type: Update

    folder_id: flags.0?int
    peer: Peer
    max_id: int
    still_unread_count: int
    pts: int
    pts_count: int
    """
    CONSTRUCTOR_ID = 0x9c974fdf
    QUALNAME = 'updateReadHistoryInbox'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('folder_id', 'folder_id', 'flags.0?int'),
        ('peer', 'peer', 'Peer'),
        ('max_id', 'max_id', 'int'),
        ('still_unread_count', 'still_unread_count', 'int'),
        ('pts', 'pts', 'int'),
        ('pts_count', 'pts_count', 'int'),
    )

    def __init__(self, peer: 'TLObject', max_id: int, still_unread_count: int, pts: int, pts_count: int, folder_id: int = None):
        self.folder_id = folder_id
        self.peer = peer
        self.max_id = max_id
        self.still_unread_count = still_unread_count
        self.pts = pts
        self.pts_count = pts_count


@register
class UpdateReadHistoryOutbox(TLObject):
    """
    TL: updateReadHistoryOutbox  (0x2f2f21bf)
    Type: Update

    peer: Peer
    max_id: int
    pts: int
    pts_count: int
    """
    CONSTRUCTOR_ID = 0x2f2f21bf
    QUALNAME = 'updateReadHistoryOutbox'
    _PARAMS = (
        ('peer', 'peer', 'Peer'),
        ('max_id', 'max_id', 'int'),
        ('pts', 'pts', 'int'),
        ('pts_count', 'pts_count', 'int'),
    )

    def __init__(self, peer: 'TLObject', max_id: int, pts: int, pts_count: int):
        self.peer = peer
        self.max_id = max_id
        self.pts = pts
        self.pts_count = pts_count


@register
class UpdateWebPage(TLObject):
    """
    TL: updateWebPage  (0x7f891213)
    Type: Update

    webpage: WebPage
    pts: int
    pts_count: int
    """
    CONSTRUCTOR_ID = 0x7f891213
    QUALNAME = 'updateWebPage'
    _PARAMS = (
        ('webpage', 'webpage', 'WebPage'),
        ('pts', 'pts', 'int'),
        ('pts_count', 'pts_count', 'int'),
    )

    def __init__(self, webpage: 'TLObject', pts: int, pts_count: int):
        self.webpage = webpage
        self.pts = pts
        self.pts_count = pts_count


@register
class UpdateReadMessagesContents(TLObject):
    """
    TL: updateReadMessagesContents  (0x68c13933)
    Type: Update

    messages: Vector<int>
    pts: int
    pts_count: int
    """
    CONSTRUCTOR_ID = 0x68c13933
    QUALNAME = 'updateReadMessagesContents'
    _PARAMS = (
        ('messages', 'messages', 'Vector<int>'),
        ('pts', 'pts', 'int'),
        ('pts_count', 'pts_count', 'int'),
    )

    def __init__(self, messages: list, pts: int, pts_count: int):
        self.messages = messages
        self.pts = pts
        self.pts_count = pts_count


@register
class UpdateChannelTooLong(TLObject):
    """
    TL: updateChannelTooLong  (0x108d941f)
    Type: Update

    channel_id: long
    pts: flags.0?int
    """
    CONSTRUCTOR_ID = 0x108d941f
    QUALNAME = 'updateChannelTooLong'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('channel_id', 'channel_id', 'long'),
        ('pts', 'pts', 'flags.0?int'),
    )

    def __init__(self, channel_id: int, pts: int = None):
        self.channel_id = channel_id
        self.pts = pts


@register
class UpdateChannel(TLObject):
    """
    TL: updateChannel  (0x635b4c09)
    Type: Update

    channel_id: long
    """
    CONSTRUCTOR_ID = 0x635b4c09
    QUALNAME = 'updateChannel'
    _PARAMS = (
        ('channel_id', 'channel_id', 'long'),
    )

    def __init__(self, channel_id: int):
        self.channel_id = channel_id


@register
class UpdateNewChannelMessage(TLObject):
    """
    TL: updateNewChannelMessage  (0x62ba04d9)
    Type: Update

    message: Message
    pts: int
    pts_count: int
    """
    CONSTRUCTOR_ID = 0x62ba04d9
    QUALNAME = 'updateNewChannelMessage'
    _PARAMS = (
        ('message', 'message', 'Message'),
        ('pts', 'pts', 'int'),
        ('pts_count', 'pts_count', 'int'),
    )

    def __init__(self, message: 'TLObject', pts: int, pts_count: int):
        self.message = message
        self.pts = pts
        self.pts_count = pts_count


@register
class UpdateReadChannelInbox(TLObject):
    """
    TL: updateReadChannelInbox  (0x922e6e10)
    Type: Update

    folder_id: flags.0?int
    channel_id: long
    max_id: int
    still_unread_count: int
    pts: int
    """
    CONSTRUCTOR_ID = 0x922e6e10
    QUALNAME = 'updateReadChannelInbox'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('folder_id', 'folder_id', 'flags.0?int'),
        ('channel_id', 'channel_id', 'long'),
        ('max_id', 'max_id', 'int'),
        ('still_unread_count', 'still_unread_count', 'int'),
        ('pts', 'pts', 'int'),
    )

    def __init__(self, channel_id: int, max_id: int, still_unread_count: int, pts: int, folder_id: int = None):
        self.folder_id = folder_id
        self.channel_id = channel_id
        self.max_id = max_id
        self.still_unread_count = still_unread_count
        self.pts = pts


@register
class UpdateDeleteChannelMessages(TLObject):
    """
    TL: updateDeleteChannelMessages  (0xc32d5b12)
    Type: Update

    channel_id: long
    messages: Vector<int>
    pts: int
    pts_count: int
    """
    CONSTRUCTOR_ID = 0xc32d5b12
    QUALNAME = 'updateDeleteChannelMessages'
    _PARAMS = (
        ('channel_id', 'channel_id', 'long'),
        ('messages', 'messages', 'Vector<int>'),
        ('pts', 'pts', 'int'),
        ('pts_count', 'pts_count', 'int'),
    )

    def __init__(self, channel_id: int, messages: list, pts: int, pts_count: int):
        self.channel_id = channel_id
        self.messages = messages
        self.pts = pts
        self.pts_count = pts_count


@register
class UpdateChannelMessageViews(TLObject):
    """
    TL: updateChannelMessageViews  (0xf226ac08)
    Type: Update

    channel_id: long
    id: int
    views: int
    """
    CONSTRUCTOR_ID = 0xf226ac08
    QUALNAME = 'updateChannelMessageViews'
    _PARAMS = (
        ('channel_id', 'channel_id', 'long'),
        ('id', 'id', 'int'),
        ('views', 'views', 'int'),
    )

    def __init__(self, channel_id: int, id: int, views: int):
        self.channel_id = channel_id
        self.id = id
        self.views = views


@register
class UpdateChatParticipantAdmin(TLObject):
    """
    TL: updateChatParticipantAdmin  (0xd7ca61a2)
    Type: Update

    chat_id: long
    user_id: long
    is_admin: Bool
    version: int
    """
    CONSTRUCTOR_ID = 0xd7ca61a2
    QUALNAME = 'updateChatParticipantAdmin'
    _PARAMS = (
        ('chat_id', 'chat_id', 'long'),
        ('user_id', 'user_id', 'long'),
        ('is_admin', 'is_admin', 'Bool'),
        ('version', 'version', 'int'),
    )

    def __init__(self, chat_id: int, user_id: int, is_admin: bool, version: int):
        self.chat_id = chat_id
        self.user_id = user_id
        self.is_admin = is_admin
        self.version = version


@register
class UpdateNewStickerSet(TLObject):
    """
    TL: updateNewStickerSet  (0x688a30aa)
    Type: Update

    stickerset: messages.StickerSet
    """
    CONSTRUCTOR_ID = 0x688a30aa
    QUALNAME = 'updateNewStickerSet'
    _PARAMS = (
        ('stickerset', 'stickerset', 'messages.StickerSet'),
    )

    def __init__(self, stickerset: 'TLObject'):
        self.stickerset = stickerset


@register
class UpdateStickerSetsOrder(TLObject):
    """
    TL: updateStickerSetsOrder  (0x0bb2d201)
    Type: Update

    masks: flags.0?true
    order: Vector<long>
    """
    CONSTRUCTOR_ID = 0x0bb2d201
    QUALNAME = 'updateStickerSetsOrder'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('masks', 'masks', 'flags.0?true'),
        ('order', 'order', 'Vector<long>'),
    )

    def __init__(self, order: list, masks: bool = None):
        self.masks = masks
        self.order = order


@register
class UpdateStickerSets(TLObject):
    """
    TL: updateStickerSets  (0x43ae3dec)
    Type: Update
    """
    CONSTRUCTOR_ID = 0x43ae3dec
    QUALNAME = 'updateStickerSets'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class UpdateSavedGifs(TLObject):
    """
    TL: updateSavedGifs  (0x9375341e)
    Type: Update
    """
    CONSTRUCTOR_ID = 0x9375341e
    QUALNAME = 'updateSavedGifs'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class UpdateBotInlineQuery(TLObject):
    """
    TL: updateBotInlineQuery  (0x496f379c)
    Type: Update

    query_id: long
    user_id: long
    query: string
    geo: flags.0?GeoPoint
    peer_type: flags.1?InlineQueryPeerType
    offset: string
    """
    CONSTRUCTOR_ID = 0x496f379c
    QUALNAME = 'updateBotInlineQuery'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('query_id', 'query_id', 'long'),
        ('user_id', 'user_id', 'long'),
        ('query', 'query', 'string'),
        ('geo', 'geo', 'flags.0?GeoPoint'),
        ('peer_type', 'peer_type', 'flags.1?InlineQueryPeerType'),
        ('offset', 'offset', 'string'),
    )

    def __init__(self, query_id: int, user_id: int, query: str, offset: str, geo: 'TLObject' = None, peer_type: 'TLObject' = None):
        self.query_id = query_id
        self.user_id = user_id
        self.query = query
        self.geo = geo
        self.peer_type = peer_type
        self.offset = offset


@register
class UpdateBotInlineSend(TLObject):
    """
    TL: updateBotInlineSend  (0x12f12a07)
    Type: Update

    user_id: long
    query: string
    geo: flags.0?GeoPoint
    id: string
    msg_id: flags.1?InputBotInlineMessageID
    """
    CONSTRUCTOR_ID = 0x12f12a07
    QUALNAME = 'updateBotInlineSend'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('user_id', 'user_id', 'long'),
        ('query', 'query', 'string'),
        ('geo', 'geo', 'flags.0?GeoPoint'),
        ('id', 'id', 'string'),
        ('msg_id', 'msg_id', 'flags.1?InputBotInlineMessageID'),
    )

    def __init__(self, user_id: int, query: str, id: str, geo: 'TLObject' = None, msg_id: 'TLObject' = None):
        self.user_id = user_id
        self.query = query
        self.geo = geo
        self.id = id
        self.msg_id = msg_id


@register
class UpdateEditChannelMessage(TLObject):
    """
    TL: updateEditChannelMessage  (0x1b3f4df7)
    Type: Update

    message: Message
    pts: int
    pts_count: int
    """
    CONSTRUCTOR_ID = 0x1b3f4df7
    QUALNAME = 'updateEditChannelMessage'
    _PARAMS = (
        ('message', 'message', 'Message'),
        ('pts', 'pts', 'int'),
        ('pts_count', 'pts_count', 'int'),
    )

    def __init__(self, message: 'TLObject', pts: int, pts_count: int):
        self.message = message
        self.pts = pts
        self.pts_count = pts_count


@register
class UpdateBotCallbackQuery(TLObject):
    """
    TL: updateBotCallbackQuery  (0xb9cfc48d)
    Type: Update

    query_id: long
    user_id: long
    peer: Peer
    msg_id: int
    chat_instance: long
    data: flags.0?bytes
    game_short_name: flags.1?string
    """
    CONSTRUCTOR_ID = 0xb9cfc48d
    QUALNAME = 'updateBotCallbackQuery'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('query_id', 'query_id', 'long'),
        ('user_id', 'user_id', 'long'),
        ('peer', 'peer', 'Peer'),
        ('msg_id', 'msg_id', 'int'),
        ('chat_instance', 'chat_instance', 'long'),
        ('data', 'data', 'flags.0?bytes'),
        ('game_short_name', 'game_short_name', 'flags.1?string'),
    )

    def __init__(self, query_id: int, user_id: int, peer: 'TLObject', msg_id: int, chat_instance: int, data: bytes = None, game_short_name: str = None):
        self.query_id = query_id
        self.user_id = user_id
        self.peer = peer
        self.msg_id = msg_id
        self.chat_instance = chat_instance
        self.data = data
        self.game_short_name = game_short_name


@register
class UpdateEditMessage(TLObject):
    """
    TL: updateEditMessage  (0xe40370a3)
    Type: Update

    message: Message
    pts: int
    pts_count: int
    """
    CONSTRUCTOR_ID = 0xe40370a3
    QUALNAME = 'updateEditMessage'
    _PARAMS = (
        ('message', 'message', 'Message'),
        ('pts', 'pts', 'int'),
        ('pts_count', 'pts_count', 'int'),
    )

    def __init__(self, message: 'TLObject', pts: int, pts_count: int):
        self.message = message
        self.pts = pts
        self.pts_count = pts_count


@register
class UpdateInlineBotCallbackQuery(TLObject):
    """
    TL: updateInlineBotCallbackQuery  (0x691e9052)
    Type: Update

    query_id: long
    user_id: long
    msg_id: InputBotInlineMessageID
    chat_instance: long
    data: flags.0?bytes
    game_short_name: flags.1?string
    """
    CONSTRUCTOR_ID = 0x691e9052
    QUALNAME = 'updateInlineBotCallbackQuery'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('query_id', 'query_id', 'long'),
        ('user_id', 'user_id', 'long'),
        ('msg_id', 'msg_id', 'InputBotInlineMessageID'),
        ('chat_instance', 'chat_instance', 'long'),
        ('data', 'data', 'flags.0?bytes'),
        ('game_short_name', 'game_short_name', 'flags.1?string'),
    )

    def __init__(self, query_id: int, user_id: int, msg_id: 'TLObject', chat_instance: int, data: bytes = None, game_short_name: str = None):
        self.query_id = query_id
        self.user_id = user_id
        self.msg_id = msg_id
        self.chat_instance = chat_instance
        self.data = data
        self.game_short_name = game_short_name


@register
class UpdateReadChannelOutbox(TLObject):
    """
    TL: updateReadChannelOutbox  (0xb75f99a9)
    Type: Update

    channel_id: long
    max_id: int
    """
    CONSTRUCTOR_ID = 0xb75f99a9
    QUALNAME = 'updateReadChannelOutbox'
    _PARAMS = (
        ('channel_id', 'channel_id', 'long'),
        ('max_id', 'max_id', 'int'),
    )

    def __init__(self, channel_id: int, max_id: int):
        self.channel_id = channel_id
        self.max_id = max_id


@register
class UpdateDraftMessage(TLObject):
    """
    TL: updateDraftMessage  (0xee2bb969)
    Type: Update

    peer: Peer
    draft: DraftMessage
    """
    CONSTRUCTOR_ID = 0xee2bb969
    QUALNAME = 'updateDraftMessage'
    _PARAMS = (
        ('peer', 'peer', 'Peer'),
        ('draft', 'draft', 'DraftMessage'),
    )

    def __init__(self, peer: 'TLObject', draft: 'TLObject'):
        self.peer = peer
        self.draft = draft


@register
class UpdateReadFeaturedStickers(TLObject):
    """
    TL: updateReadFeaturedStickers  (0x571d2742)
    Type: Update
    """
    CONSTRUCTOR_ID = 0x571d2742
    QUALNAME = 'updateReadFeaturedStickers'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class UpdateRecentStickers(TLObject):
    """
    TL: updateRecentStickers  (0x9a422c20)
    Type: Update
    """
    CONSTRUCTOR_ID = 0x9a422c20
    QUALNAME = 'updateRecentStickers'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class UpdateConfig(TLObject):
    """
    TL: updateConfig  (0xa229dd06)
    Type: Update
    """
    CONSTRUCTOR_ID = 0xa229dd06
    QUALNAME = 'updateConfig'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class UpdatePtsChanged(TLObject):
    """
    TL: updatePtsChanged  (0x3354678f)
    Type: Update
    """
    CONSTRUCTOR_ID = 0x3354678f
    QUALNAME = 'updatePtsChanged'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class UpdateChannelWebPage(TLObject):
    """
    TL: updateChannelWebPage  (0x2f2ba99f)
    Type: Update

    channel_id: long
    webpage: WebPage
    pts: int
    pts_count: int
    """
    CONSTRUCTOR_ID = 0x2f2ba99f
    QUALNAME = 'updateChannelWebPage'
    _PARAMS = (
        ('channel_id', 'channel_id', 'long'),
        ('webpage', 'webpage', 'WebPage'),
        ('pts', 'pts', 'int'),
        ('pts_count', 'pts_count', 'int'),
    )

    def __init__(self, channel_id: int, webpage: 'TLObject', pts: int, pts_count: int):
        self.channel_id = channel_id
        self.webpage = webpage
        self.pts = pts
        self.pts_count = pts_count


@register
class UpdateDialogPinned(TLObject):
    """
    TL: updateDialogPinned  (0x6e6fe51c)
    Type: Update

    pinned: flags.0?true
    folder_id: flags.1?int
    peer: DialogPeer
    """
    CONSTRUCTOR_ID = 0x6e6fe51c
    QUALNAME = 'updateDialogPinned'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('pinned', 'pinned', 'flags.0?true'),
        ('folder_id', 'folder_id', 'flags.1?int'),
        ('peer', 'peer', 'DialogPeer'),
    )

    def __init__(self, peer: 'TLObject', pinned: bool = None, folder_id: int = None):
        self.pinned = pinned
        self.folder_id = folder_id
        self.peer = peer


@register
class UpdatePinnedDialogs(TLObject):
    """
    TL: updatePinnedDialogs  (0xfa0f3ca2)
    Type: Update

    folder_id: flags.1?int
    order: flags.0?Vector<DialogPeer>
    """
    CONSTRUCTOR_ID = 0xfa0f3ca2
    QUALNAME = 'updatePinnedDialogs'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('folder_id', 'folder_id', 'flags.1?int'),
        ('order', 'order', 'flags.0?Vector<DialogPeer>'),
    )

    def __init__(self, folder_id: int = None, order: list = None):
        self.folder_id = folder_id
        self.order = order


@register
class UpdateBotWebhookJSON(TLObject):
    """
    TL: updateBotWebhookJSON  (0x8317c0c3)
    Type: Update

    data: DataJSON
    """
    CONSTRUCTOR_ID = 0x8317c0c3
    QUALNAME = 'updateBotWebhookJSON'
    _PARAMS = (
        ('data', 'data', 'DataJSON'),
    )

    def __init__(self, data: 'TLObject'):
        self.data = data


@register
class UpdateBotWebhookJSONQuery(TLObject):
    """
    TL: updateBotWebhookJSONQuery  (0x9b9240a6)
    Type: Update

    query_id: long
    data: DataJSON
    timeout: int
    """
    CONSTRUCTOR_ID = 0x9b9240a6
    QUALNAME = 'updateBotWebhookJSONQuery'
    _PARAMS = (
        ('query_id', 'query_id', 'long'),
        ('data', 'data', 'DataJSON'),
        ('timeout', 'timeout', 'int'),
    )

    def __init__(self, query_id: int, data: 'TLObject', timeout: int):
        self.query_id = query_id
        self.data = data
        self.timeout = timeout


@register
class UpdateBotShippingQuery(TLObject):
    """
    TL: updateBotShippingQuery  (0xb5aefd7d)
    Type: Update

    query_id: long
    user_id: long
    payload: bytes
    shipping_address: PostAddress
    """
    CONSTRUCTOR_ID = 0xb5aefd7d
    QUALNAME = 'updateBotShippingQuery'
    _PARAMS = (
        ('query_id', 'query_id', 'long'),
        ('user_id', 'user_id', 'long'),
        ('payload', 'payload', 'bytes'),
        ('shipping_address', 'shipping_address', 'PostAddress'),
    )

    def __init__(self, query_id: int, user_id: int, payload: bytes, shipping_address: 'TLObject'):
        self.query_id = query_id
        self.user_id = user_id
        self.payload = payload
        self.shipping_address = shipping_address


@register
class UpdateBotPrecheckoutQuery(TLObject):
    """
    TL: updateBotPrecheckoutQuery  (0x8caa9a96)
    Type: Update

    query_id: long
    user_id: long
    payload: bytes
    info: flags.0?PaymentRequestedInfo
    shipping_option_id: flags.1?string
    currency: string
    total_amount: long
    """
    CONSTRUCTOR_ID = 0x8caa9a96
    QUALNAME = 'updateBotPrecheckoutQuery'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('query_id', 'query_id', 'long'),
        ('user_id', 'user_id', 'long'),
        ('payload', 'payload', 'bytes'),
        ('info', 'info', 'flags.0?PaymentRequestedInfo'),
        ('shipping_option_id', 'shipping_option_id', 'flags.1?string'),
        ('currency', 'currency', 'string'),
        ('total_amount', 'total_amount', 'long'),
    )

    def __init__(self, query_id: int, user_id: int, payload: bytes, currency: str, total_amount: int, info: 'TLObject' = None, shipping_option_id: str = None):
        self.query_id = query_id
        self.user_id = user_id
        self.payload = payload
        self.info = info
        self.shipping_option_id = shipping_option_id
        self.currency = currency
        self.total_amount = total_amount


@register
class UpdatePhoneCall(TLObject):
    """
    TL: updatePhoneCall  (0xab0f6b1e)
    Type: Update

    phone_call: PhoneCall
    """
    CONSTRUCTOR_ID = 0xab0f6b1e
    QUALNAME = 'updatePhoneCall'
    _PARAMS = (
        ('phone_call', 'phone_call', 'PhoneCall'),
    )

    def __init__(self, phone_call: 'TLObject'):
        self.phone_call = phone_call


@register
class UpdateLangPackTooLong(TLObject):
    """
    TL: updateLangPackTooLong  (0x46560264)
    Type: Update

    lang_code: string
    """
    CONSTRUCTOR_ID = 0x46560264
    QUALNAME = 'updateLangPackTooLong'
    _PARAMS = (
        ('lang_code', 'lang_code', 'string'),
    )

    def __init__(self, lang_code: str):
        self.lang_code = lang_code


@register
class UpdateLangPack(TLObject):
    """
    TL: updateLangPack  (0x56022f4d)
    Type: Update

    difference: LangPackDifference
    """
    CONSTRUCTOR_ID = 0x56022f4d
    QUALNAME = 'updateLangPack'
    _PARAMS = (
        ('difference', 'difference', 'LangPackDifference'),
    )

    def __init__(self, difference: 'TLObject'):
        self.difference = difference


@register
class UpdateFavedStickers(TLObject):
    """
    TL: updateFavedStickers  (0xe511996d)
    Type: Update
    """
    CONSTRUCTOR_ID = 0xe511996d
    QUALNAME = 'updateFavedStickers'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class UpdateChannelReadMessagesContents(TLObject):
    """
    TL: updateChannelReadMessagesContents  (0x44bdd535)
    Type: Update

    channel_id: long
    messages: Vector<int>
    """
    CONSTRUCTOR_ID = 0x44bdd535
    QUALNAME = 'updateChannelReadMessagesContents'
    _PARAMS = (
        ('channel_id', 'channel_id', 'long'),
        ('messages', 'messages', 'Vector<int>'),
    )

    def __init__(self, channel_id: int, messages: list):
        self.channel_id = channel_id
        self.messages = messages


@register
class UpdateContactsReset(TLObject):
    """
    TL: updateContactsReset  (0x7084a7be)
    Type: Update
    """
    CONSTRUCTOR_ID = 0x7084a7be
    QUALNAME = 'updateContactsReset'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class UpdateChannelAvailableMessages(TLObject):
    """
    TL: updateChannelAvailableMessages  (0xb23fc698)
    Type: Update

    channel_id: long
    available_min_id: int
    """
    CONSTRUCTOR_ID = 0xb23fc698
    QUALNAME = 'updateChannelAvailableMessages'
    _PARAMS = (
        ('channel_id', 'channel_id', 'long'),
        ('available_min_id', 'available_min_id', 'int'),
    )

    def __init__(self, channel_id: int, available_min_id: int):
        self.channel_id = channel_id
        self.available_min_id = available_min_id


@register
class UpdateDialogUnreadMark(TLObject):
    """
    TL: updateDialogUnreadMark  (0xe16459c3)
    Type: Update

    unread: flags.0?true
    peer: DialogPeer
    """
    CONSTRUCTOR_ID = 0xe16459c3
    QUALNAME = 'updateDialogUnreadMark'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('unread', 'unread', 'flags.0?true'),
        ('peer', 'peer', 'DialogPeer'),
    )

    def __init__(self, peer: 'TLObject', unread: bool = None):
        self.unread = unread
        self.peer = peer


@register
class UpdateMessagePoll(TLObject):
    """
    TL: updateMessagePoll  (0xaca1657b)
    Type: Update

    poll_id: long
    poll: flags.0?Poll
    results: PollResults
    """
    CONSTRUCTOR_ID = 0xaca1657b
    QUALNAME = 'updateMessagePoll'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('poll_id', 'poll_id', 'long'),
        ('poll', 'poll', 'flags.0?Poll'),
        ('results', 'results', 'PollResults'),
    )

    def __init__(self, poll_id: int, results: 'TLObject', poll: 'TLObject' = None):
        self.poll_id = poll_id
        self.poll = poll
        self.results = results


@register
class UpdateChatDefaultBannedRights(TLObject):
    """
    TL: updateChatDefaultBannedRights  (0x54c01850)
    Type: Update

    peer: Peer
    default_banned_rights: ChatBannedRights
    version: int
    """
    CONSTRUCTOR_ID = 0x54c01850
    QUALNAME = 'updateChatDefaultBannedRights'
    _PARAMS = (
        ('peer', 'peer', 'Peer'),
        ('default_banned_rights', 'default_banned_rights', 'ChatBannedRights'),
        ('version', 'version', 'int'),
    )

    def __init__(self, peer: 'TLObject', default_banned_rights: 'TLObject', version: int):
        self.peer = peer
        self.default_banned_rights = default_banned_rights
        self.version = version


@register
class UpdateFolderPeers(TLObject):
    """
    TL: updateFolderPeers  (0x19360dc0)
    Type: Update

    folder_peers: Vector<FolderPeer>
    pts: int
    pts_count: int
    """
    CONSTRUCTOR_ID = 0x19360dc0
    QUALNAME = 'updateFolderPeers'
    _PARAMS = (
        ('folder_peers', 'folder_peers', 'Vector<FolderPeer>'),
        ('pts', 'pts', 'int'),
        ('pts_count', 'pts_count', 'int'),
    )

    def __init__(self, folder_peers: list, pts: int, pts_count: int):
        self.folder_peers = folder_peers
        self.pts = pts
        self.pts_count = pts_count


@register
class UpdatePeerSettings(TLObject):
    """
    TL: updatePeerSettings  (0x6a7e7366)
    Type: Update

    peer: Peer
    settings: PeerSettings
    """
    CONSTRUCTOR_ID = 0x6a7e7366
    QUALNAME = 'updatePeerSettings'
    _PARAMS = (
        ('peer', 'peer', 'Peer'),
        ('settings', 'settings', 'PeerSettings'),
    )

    def __init__(self, peer: 'TLObject', settings: 'TLObject'):
        self.peer = peer
        self.settings = settings


@register
class UpdatePeerLocated(TLObject):
    """
    TL: updatePeerLocated  (0xb4afcfb0)
    Type: Update

    peers: Vector<PeerLocated>
    """
    CONSTRUCTOR_ID = 0xb4afcfb0
    QUALNAME = 'updatePeerLocated'
    _PARAMS = (
        ('peers', 'peers', 'Vector<PeerLocated>'),
    )

    def __init__(self, peers: list):
        self.peers = peers


@register
class UpdateNewScheduledMessage(TLObject):
    """
    TL: updateNewScheduledMessage  (0x39a51dfb)
    Type: Update

    message: Message
    """
    CONSTRUCTOR_ID = 0x39a51dfb
    QUALNAME = 'updateNewScheduledMessage'
    _PARAMS = (
        ('message', 'message', 'Message'),
    )

    def __init__(self, message: 'TLObject'):
        self.message = message


@register
class UpdateDeleteScheduledMessages(TLObject):
    """
    TL: updateDeleteScheduledMessages  (0x90866cee)
    Type: Update

    peer: Peer
    messages: Vector<int>
    """
    CONSTRUCTOR_ID = 0x90866cee
    QUALNAME = 'updateDeleteScheduledMessages'
    _PARAMS = (
        ('peer', 'peer', 'Peer'),
        ('messages', 'messages', 'Vector<int>'),
    )

    def __init__(self, peer: 'TLObject', messages: list):
        self.peer = peer
        self.messages = messages


@register
class UpdateTheme(TLObject):
    """
    TL: updateTheme  (0x8216fba3)
    Type: Update

    theme: Theme
    """
    CONSTRUCTOR_ID = 0x8216fba3
    QUALNAME = 'updateTheme'
    _PARAMS = (
        ('theme', 'theme', 'Theme'),
    )

    def __init__(self, theme: 'TLObject'):
        self.theme = theme


@register
class UpdateGeoLiveViewed(TLObject):
    """
    TL: updateGeoLiveViewed  (0x871fb939)
    Type: Update

    peer: Peer
    msg_id: int
    """
    CONSTRUCTOR_ID = 0x871fb939
    QUALNAME = 'updateGeoLiveViewed'
    _PARAMS = (
        ('peer', 'peer', 'Peer'),
        ('msg_id', 'msg_id', 'int'),
    )

    def __init__(self, peer: 'TLObject', msg_id: int):
        self.peer = peer
        self.msg_id = msg_id


@register
class UpdateLoginToken(TLObject):
    """
    TL: updateLoginToken  (0x564fe691)
    Type: Update
    """
    CONSTRUCTOR_ID = 0x564fe691
    QUALNAME = 'updateLoginToken'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class UpdateMessagePollVote(TLObject):
    """
    TL: updateMessagePollVote  (0x106395c9)
    Type: Update

    poll_id: long
    user_id: long
    options: Vector<bytes>
    qts: int
    """
    CONSTRUCTOR_ID = 0x106395c9
    QUALNAME = 'updateMessagePollVote'
    _PARAMS = (
        ('poll_id', 'poll_id', 'long'),
        ('user_id', 'user_id', 'long'),
        ('options', 'options', 'Vector<bytes>'),
        ('qts', 'qts', 'int'),
    )

    def __init__(self, poll_id: int, user_id: int, options: list, qts: int):
        self.poll_id = poll_id
        self.user_id = user_id
        self.options = options
        self.qts = qts


@register
class UpdateDialogFilter(TLObject):
    """
    TL: updateDialogFilter  (0x26ffde7d)
    Type: Update

    id: int
    filter: flags.0?DialogFilter
    """
    CONSTRUCTOR_ID = 0x26ffde7d
    QUALNAME = 'updateDialogFilter'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('id', 'id', 'int'),
        ('filter', 'filter', 'flags.0?DialogFilter'),
    )

    def __init__(self, id: int, filter: 'TLObject' = None):
        self.id = id
        self.filter = filter


@register
class UpdateDialogFilterOrder(TLObject):
    """
    TL: updateDialogFilterOrder  (0xa5d72105)
    Type: Update

    order: Vector<int>
    """
    CONSTRUCTOR_ID = 0xa5d72105
    QUALNAME = 'updateDialogFilterOrder'
    _PARAMS = (
        ('order', 'order', 'Vector<int>'),
    )

    def __init__(self, order: list):
        self.order = order


@register
class UpdateDialogFilters(TLObject):
    """
    TL: updateDialogFilters  (0x3504914f)
    Type: Update
    """
    CONSTRUCTOR_ID = 0x3504914f
    QUALNAME = 'updateDialogFilters'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class UpdatePhoneCallSignalingData(TLObject):
    """
    TL: updatePhoneCallSignalingData  (0x2661bf09)
    Type: Update

    phone_call_id: long
    data: bytes
    """
    CONSTRUCTOR_ID = 0x2661bf09
    QUALNAME = 'updatePhoneCallSignalingData'
    _PARAMS = (
        ('phone_call_id', 'phone_call_id', 'long'),
        ('data', 'data', 'bytes'),
    )

    def __init__(self, phone_call_id: int, data: bytes):
        self.phone_call_id = phone_call_id
        self.data = data


@register
class UpdateChannelMessageForwards(TLObject):
    """
    TL: updateChannelMessageForwards  (0xd29a27f4)
    Type: Update

    channel_id: long
    id: int
    forwards: int
    """
    CONSTRUCTOR_ID = 0xd29a27f4
    QUALNAME = 'updateChannelMessageForwards'
    _PARAMS = (
        ('channel_id', 'channel_id', 'long'),
        ('id', 'id', 'int'),
        ('forwards', 'forwards', 'int'),
    )

    def __init__(self, channel_id: int, id: int, forwards: int):
        self.channel_id = channel_id
        self.id = id
        self.forwards = forwards


@register
class UpdateReadChannelDiscussionInbox(TLObject):
    """
    TL: updateReadChannelDiscussionInbox  (0xd6b19546)
    Type: Update

    channel_id: long
    top_msg_id: int
    read_max_id: int
    broadcast_id: flags.0?long
    broadcast_post: flags.0?int
    """
    CONSTRUCTOR_ID = 0xd6b19546
    QUALNAME = 'updateReadChannelDiscussionInbox'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('channel_id', 'channel_id', 'long'),
        ('top_msg_id', 'top_msg_id', 'int'),
        ('read_max_id', 'read_max_id', 'int'),
        ('broadcast_id', 'broadcast_id', 'flags.0?long'),
        ('broadcast_post', 'broadcast_post', 'flags.0?int'),
    )

    def __init__(self, channel_id: int, top_msg_id: int, read_max_id: int, broadcast_id: int = None, broadcast_post: int = None):
        self.channel_id = channel_id
        self.top_msg_id = top_msg_id
        self.read_max_id = read_max_id
        self.broadcast_id = broadcast_id
        self.broadcast_post = broadcast_post


@register
class UpdateReadChannelDiscussionOutbox(TLObject):
    """
    TL: updateReadChannelDiscussionOutbox  (0x695c9e7c)
    Type: Update

    channel_id: long
    top_msg_id: int
    read_max_id: int
    """
    CONSTRUCTOR_ID = 0x695c9e7c
    QUALNAME = 'updateReadChannelDiscussionOutbox'
    _PARAMS = (
        ('channel_id', 'channel_id', 'long'),
        ('top_msg_id', 'top_msg_id', 'int'),
        ('read_max_id', 'read_max_id', 'int'),
    )

    def __init__(self, channel_id: int, top_msg_id: int, read_max_id: int):
        self.channel_id = channel_id
        self.top_msg_id = top_msg_id
        self.read_max_id = read_max_id


@register
class UpdatePeerBlocked(TLObject):
    """
    TL: updatePeerBlocked  (0x246a4b22)
    Type: Update

    peer_id: Peer
    blocked: Bool
    """
    CONSTRUCTOR_ID = 0x246a4b22
    QUALNAME = 'updatePeerBlocked'
    _PARAMS = (
        ('peer_id', 'peer_id', 'Peer'),
        ('blocked', 'blocked', 'Bool'),
    )

    def __init__(self, peer_id: 'TLObject', blocked: bool):
        self.peer_id = peer_id
        self.blocked = blocked


@register
class UpdateChannelUserTyping(TLObject):
    """
    TL: updateChannelUserTyping  (0x8c88c923)
    Type: Update

    channel_id: long
    top_msg_id: flags.0?int
    from_id: Peer
    action: SendMessageAction
    """
    CONSTRUCTOR_ID = 0x8c88c923
    QUALNAME = 'updateChannelUserTyping'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('channel_id', 'channel_id', 'long'),
        ('top_msg_id', 'top_msg_id', 'flags.0?int'),
        ('from_id', 'from_id', 'Peer'),
        ('action', 'action', 'SendMessageAction'),
    )

    def __init__(self, channel_id: int, from_id: 'TLObject', action: 'TLObject', top_msg_id: int = None):
        self.channel_id = channel_id
        self.top_msg_id = top_msg_id
        self.from_id = from_id
        self.action = action


@register
class UpdatePinnedMessages(TLObject):
    """
    TL: updatePinnedMessages  (0xed85eab5)
    Type: Update

    pinned: flags.0?true
    peer: Peer
    messages: Vector<int>
    pts: int
    pts_count: int
    """
    CONSTRUCTOR_ID = 0xed85eab5
    QUALNAME = 'updatePinnedMessages'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('pinned', 'pinned', 'flags.0?true'),
        ('peer', 'peer', 'Peer'),
        ('messages', 'messages', 'Vector<int>'),
        ('pts', 'pts', 'int'),
        ('pts_count', 'pts_count', 'int'),
    )

    def __init__(self, peer: 'TLObject', messages: list, pts: int, pts_count: int, pinned: bool = None):
        self.pinned = pinned
        self.peer = peer
        self.messages = messages
        self.pts = pts
        self.pts_count = pts_count


@register
class UpdatePinnedChannelMessages(TLObject):
    """
    TL: updatePinnedChannelMessages  (0x5bb98608)
    Type: Update

    pinned: flags.0?true
    channel_id: long
    messages: Vector<int>
    pts: int
    pts_count: int
    """
    CONSTRUCTOR_ID = 0x5bb98608
    QUALNAME = 'updatePinnedChannelMessages'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('pinned', 'pinned', 'flags.0?true'),
        ('channel_id', 'channel_id', 'long'),
        ('messages', 'messages', 'Vector<int>'),
        ('pts', 'pts', 'int'),
        ('pts_count', 'pts_count', 'int'),
    )

    def __init__(self, channel_id: int, messages: list, pts: int, pts_count: int, pinned: bool = None):
        self.pinned = pinned
        self.channel_id = channel_id
        self.messages = messages
        self.pts = pts
        self.pts_count = pts_count


@register
class UpdateChat(TLObject):
    """
    TL: updateChat  (0xf89a6a4e)
    Type: Update

    chat_id: long
    """
    CONSTRUCTOR_ID = 0xf89a6a4e
    QUALNAME = 'updateChat'
    _PARAMS = (
        ('chat_id', 'chat_id', 'long'),
    )

    def __init__(self, chat_id: int):
        self.chat_id = chat_id


@register
class UpdateGroupCallParticipants(TLObject):
    """
    TL: updateGroupCallParticipants  (0xf2ebdb4e)
    Type: Update

    call: InputGroupCall
    participants: Vector<GroupCallParticipant>
    version: int
    """
    CONSTRUCTOR_ID = 0xf2ebdb4e
    QUALNAME = 'updateGroupCallParticipants'
    _PARAMS = (
        ('call', 'call', 'InputGroupCall'),
        ('participants', 'participants', 'Vector<GroupCallParticipant>'),
        ('version', 'version', 'int'),
    )

    def __init__(self, call: 'TLObject', participants: list, version: int):
        self.call = call
        self.participants = participants
        self.version = version


@register
class UpdateGroupCall(TLObject):
    """
    TL: updateGroupCall  (0x14b24500)
    Type: Update

    chat_id: long
    call: GroupCall
    """
    CONSTRUCTOR_ID = 0x14b24500
    QUALNAME = 'updateGroupCall'
    _PARAMS = (
        ('chat_id', 'chat_id', 'long'),
        ('call', 'call', 'GroupCall'),
    )

    def __init__(self, chat_id: int, call: 'TLObject'):
        self.chat_id = chat_id
        self.call = call


@register
class UpdatePeerHistoryTTL(TLObject):
    """
    TL: updatePeerHistoryTTL  (0xbb9bb9a5)
    Type: Update

    peer: Peer
    ttl_period: flags.0?int
    """
    CONSTRUCTOR_ID = 0xbb9bb9a5
    QUALNAME = 'updatePeerHistoryTTL'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('peer', 'peer', 'Peer'),
        ('ttl_period', 'ttl_period', 'flags.0?int'),
    )

    def __init__(self, peer: 'TLObject', ttl_period: int = None):
        self.peer = peer
        self.ttl_period = ttl_period


@register
class UpdateChatParticipant(TLObject):
    """
    TL: updateChatParticipant  (0xd087663a)
    Type: Update

    chat_id: long
    date: int
    actor_id: long
    user_id: long
    prev_participant: flags.0?ChatParticipant
    new_participant: flags.1?ChatParticipant
    invite: flags.2?ExportedChatInvite
    qts: int
    """
    CONSTRUCTOR_ID = 0xd087663a
    QUALNAME = 'updateChatParticipant'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('chat_id', 'chat_id', 'long'),
        ('date', 'date', 'int'),
        ('actor_id', 'actor_id', 'long'),
        ('user_id', 'user_id', 'long'),
        ('prev_participant', 'prev_participant', 'flags.0?ChatParticipant'),
        ('new_participant', 'new_participant', 'flags.1?ChatParticipant'),
        ('invite', 'invite', 'flags.2?ExportedChatInvite'),
        ('qts', 'qts', 'int'),
    )

    def __init__(self, chat_id: int, date: int, actor_id: int, user_id: int, qts: int, prev_participant: 'TLObject' = None, new_participant: 'TLObject' = None, invite: 'TLObject' = None):
        self.chat_id = chat_id
        self.date = date
        self.actor_id = actor_id
        self.user_id = user_id
        self.prev_participant = prev_participant
        self.new_participant = new_participant
        self.invite = invite
        self.qts = qts


@register
class UpdateChannelParticipant(TLObject):
    """
    TL: updateChannelParticipant  (0x985d3abb)
    Type: Update

    channel_id: long
    date: int
    actor_id: long
    user_id: long
    prev_participant: flags.0?ChannelParticipant
    new_participant: flags.1?ChannelParticipant
    invite: flags.2?ExportedChatInvite
    qts: int
    """
    CONSTRUCTOR_ID = 0x985d3abb
    QUALNAME = 'updateChannelParticipant'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('channel_id', 'channel_id', 'long'),
        ('date', 'date', 'int'),
        ('actor_id', 'actor_id', 'long'),
        ('user_id', 'user_id', 'long'),
        ('prev_participant', 'prev_participant', 'flags.0?ChannelParticipant'),
        ('new_participant', 'new_participant', 'flags.1?ChannelParticipant'),
        ('invite', 'invite', 'flags.2?ExportedChatInvite'),
        ('qts', 'qts', 'int'),
    )

    def __init__(self, channel_id: int, date: int, actor_id: int, user_id: int, qts: int, prev_participant: 'TLObject' = None, new_participant: 'TLObject' = None, invite: 'TLObject' = None):
        self.channel_id = channel_id
        self.date = date
        self.actor_id = actor_id
        self.user_id = user_id
        self.prev_participant = prev_participant
        self.new_participant = new_participant
        self.invite = invite
        self.qts = qts


@register
class UpdateBotStopped(TLObject):
    """
    TL: updateBotStopped  (0xc4870a49)
    Type: Update

    user_id: long
    date: int
    stopped: Bool
    qts: int
    """
    CONSTRUCTOR_ID = 0xc4870a49
    QUALNAME = 'updateBotStopped'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('date', 'date', 'int'),
        ('stopped', 'stopped', 'Bool'),
        ('qts', 'qts', 'int'),
    )

    def __init__(self, user_id: int, date: int, stopped: bool, qts: int):
        self.user_id = user_id
        self.date = date
        self.stopped = stopped
        self.qts = qts


@register
class UpdateGroupCallConnection(TLObject):
    """
    TL: updateGroupCallConnection  (0x0b783982)
    Type: Update

    presentation: flags.0?true
    params: DataJSON
    """
    CONSTRUCTOR_ID = 0x0b783982
    QUALNAME = 'updateGroupCallConnection'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('presentation', 'presentation', 'flags.0?true'),
        ('params', 'params', 'DataJSON'),
    )

    def __init__(self, params: 'TLObject', presentation: bool = None):
        self.presentation = presentation
        self.params = params


@register
class UpdateBotCommands(TLObject):
    """
    TL: updateBotCommands  (0x4d712f2e)
    Type: Update

    peer: Peer
    bot_id: long
    commands: Vector<BotCommand>
    """
    CONSTRUCTOR_ID = 0x4d712f2e
    QUALNAME = 'updateBotCommands'
    _PARAMS = (
        ('peer', 'peer', 'Peer'),
        ('bot_id', 'bot_id', 'long'),
        ('commands', 'commands', 'Vector<BotCommand>'),
    )

    def __init__(self, peer: 'TLObject', bot_id: int, commands: list):
        self.peer = peer
        self.bot_id = bot_id
        self.commands = commands


@register
class UpdateBotMenuButton(TLObject):
    """
    TL: updateBotMenuButton  (0x14b85813)
    Type: Update

    bot_id: long
    button: BotMenuButton
    """
    CONSTRUCTOR_ID = 0x14b85813
    QUALNAME = 'updateBotMenuButton'
    _PARAMS = (
        ('bot_id', 'bot_id', 'long'),
        ('button', 'button', 'BotMenuButton'),
    )

    def __init__(self, bot_id: int, button: 'TLObject'):
        self.bot_id = bot_id
        self.button = button


@register
class UpdateWebViewResultSent(TLObject):
    """
    TL: updateWebViewResultSent  (0x1592b79d)
    Type: Update

    query_id: long
    """
    CONSTRUCTOR_ID = 0x1592b79d
    QUALNAME = 'updateWebViewResultSent'
    _PARAMS = (
        ('query_id', 'query_id', 'long'),
    )

    def __init__(self, query_id: int):
        self.query_id = query_id


@register
class UpdatesTooLong(TLObject):
    """
    TL: updatesTooLong  (0xe317af7e)
    Type: Updates
    """
    CONSTRUCTOR_ID = 0xe317af7e
    QUALNAME = 'updatesTooLong'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class UpdateShortMessage(TLObject):
    """
    TL: updateShortMessage  (0x313bc7f8)
    Type: Updates

    out: flags.1?true
    mentioned: flags.4?true
    media_unread: flags.5?true
    silent: flags.13?true
    id: int
    user_id: long
    message: string
    pts: int
    pts_count: int
    date: int
    fwd_from: flags.2?MessageFwdHeader
    via_bot_id: flags.11?long
    reply_to: flags.3?MessageReplyHeader
    entities: flags.7?Vector<MessageEntity>
    ttl_period: flags.25?int
    """
    CONSTRUCTOR_ID = 0x313bc7f8
    QUALNAME = 'updateShortMessage'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('out', 'out', 'flags.1?true'),
        ('mentioned', 'mentioned', 'flags.4?true'),
        ('media_unread', 'media_unread', 'flags.5?true'),
        ('silent', 'silent', 'flags.13?true'),
        ('id', 'id', 'int'),
        ('user_id', 'user_id', 'long'),
        ('message', 'message', 'string'),
        ('pts', 'pts', 'int'),
        ('pts_count', 'pts_count', 'int'),
        ('date', 'date', 'int'),
        ('fwd_from', 'fwd_from', 'flags.2?MessageFwdHeader'),
        ('via_bot_id', 'via_bot_id', 'flags.11?long'),
        ('reply_to', 'reply_to', 'flags.3?MessageReplyHeader'),
        ('entities', 'entities', 'flags.7?Vector<MessageEntity>'),
        ('ttl_period', 'ttl_period', 'flags.25?int'),
    )

    def __init__(self, id: int, user_id: int, message: str, pts: int, pts_count: int, date: int, out: bool = None, mentioned: bool = None, media_unread: bool = None, silent: bool = None, fwd_from: 'TLObject' = None, via_bot_id: int = None, reply_to: 'TLObject' = None, entities: list = None, ttl_period: int = None):
        self.out = out
        self.mentioned = mentioned
        self.media_unread = media_unread
        self.silent = silent
        self.id = id
        self.user_id = user_id
        self.message = message
        self.pts = pts
        self.pts_count = pts_count
        self.date = date
        self.fwd_from = fwd_from
        self.via_bot_id = via_bot_id
        self.reply_to = reply_to
        self.entities = entities
        self.ttl_period = ttl_period


@register
class UpdateShortChatMessage(TLObject):
    """
    TL: updateShortChatMessage  (0x4d6deea5)
    Type: Updates

    out: flags.1?true
    mentioned: flags.4?true
    media_unread: flags.5?true
    silent: flags.13?true
    id: int
    from_id: long
    chat_id: long
    message: string
    pts: int
    pts_count: int
    date: int
    fwd_from: flags.2?MessageFwdHeader
    via_bot_id: flags.11?long
    reply_to: flags.3?MessageReplyHeader
    entities: flags.7?Vector<MessageEntity>
    ttl_period: flags.25?int
    """
    CONSTRUCTOR_ID = 0x4d6deea5
    QUALNAME = 'updateShortChatMessage'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('out', 'out', 'flags.1?true'),
        ('mentioned', 'mentioned', 'flags.4?true'),
        ('media_unread', 'media_unread', 'flags.5?true'),
        ('silent', 'silent', 'flags.13?true'),
        ('id', 'id', 'int'),
        ('from_id', 'from_id', 'long'),
        ('chat_id', 'chat_id', 'long'),
        ('message', 'message', 'string'),
        ('pts', 'pts', 'int'),
        ('pts_count', 'pts_count', 'int'),
        ('date', 'date', 'int'),
        ('fwd_from', 'fwd_from', 'flags.2?MessageFwdHeader'),
        ('via_bot_id', 'via_bot_id', 'flags.11?long'),
        ('reply_to', 'reply_to', 'flags.3?MessageReplyHeader'),
        ('entities', 'entities', 'flags.7?Vector<MessageEntity>'),
        ('ttl_period', 'ttl_period', 'flags.25?int'),
    )

    def __init__(self, id: int, from_id: int, chat_id: int, message: str, pts: int, pts_count: int, date: int, out: bool = None, mentioned: bool = None, media_unread: bool = None, silent: bool = None, fwd_from: 'TLObject' = None, via_bot_id: int = None, reply_to: 'TLObject' = None, entities: list = None, ttl_period: int = None):
        self.out = out
        self.mentioned = mentioned
        self.media_unread = media_unread
        self.silent = silent
        self.id = id
        self.from_id = from_id
        self.chat_id = chat_id
        self.message = message
        self.pts = pts
        self.pts_count = pts_count
        self.date = date
        self.fwd_from = fwd_from
        self.via_bot_id = via_bot_id
        self.reply_to = reply_to
        self.entities = entities
        self.ttl_period = ttl_period


@register
class UpdateShort(TLObject):
    """
    TL: updateShort  (0x78d4dec1)
    Type: Updates

    update: Update
    date: int
    """
    CONSTRUCTOR_ID = 0x78d4dec1
    QUALNAME = 'updateShort'
    _PARAMS = (
        ('update', 'update', 'Update'),
        ('date', 'date', 'int'),
    )

    def __init__(self, update: 'TLObject', date: int):
        self.update = update
        self.date = date


@register
class UpdatesCombined(TLObject):
    """
    TL: updatesCombined  (0x725b04c3)
    Type: Updates

    updates: Vector<Update>
    users: Vector<User>
    chats: Vector<Chat>
    date: int
    seq_start: int
    seq: int
    """
    CONSTRUCTOR_ID = 0x725b04c3
    QUALNAME = 'updatesCombined'
    _PARAMS = (
        ('updates', 'updates', 'Vector<Update>'),
        ('users', 'users', 'Vector<User>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('date', 'date', 'int'),
        ('seq_start', 'seq_start', 'int'),
        ('seq', 'seq', 'int'),
    )

    def __init__(self, updates: list, users: list, chats: list, date: int, seq_start: int, seq: int):
        self.updates = updates
        self.users = users
        self.chats = chats
        self.date = date
        self.seq_start = seq_start
        self.seq = seq


@register
class Updates(TLObject):
    """
    TL: updates  (0x74ae4240)
    Type: Updates

    updates: Vector<Update>
    users: Vector<User>
    chats: Vector<Chat>
    date: int
    seq: int
    """
    CONSTRUCTOR_ID = 0x74ae4240
    QUALNAME = 'updates'
    _PARAMS = (
        ('updates', 'updates', 'Vector<Update>'),
        ('users', 'users', 'Vector<User>'),
        ('chats', 'chats', 'Vector<Chat>'),
        ('date', 'date', 'int'),
        ('seq', 'seq', 'int'),
    )

    def __init__(self, updates: list, users: list, chats: list, date: int, seq: int):
        self.updates = updates
        self.users = users
        self.chats = chats
        self.date = date
        self.seq = seq


@register
class UpdateShortSentMessage(TLObject):
    """
    TL: updateShortSentMessage  (0x9015e101)
    Type: Updates

    out: flags.1?true
    id: int
    pts: int
    pts_count: int
    date: int
    media: flags.9?MessageMedia
    entities: flags.7?Vector<MessageEntity>
    ttl_period: flags.25?int
    """
    CONSTRUCTOR_ID = 0x9015e101
    QUALNAME = 'updateShortSentMessage'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('out', 'out', 'flags.1?true'),
        ('id', 'id', 'int'),
        ('pts', 'pts', 'int'),
        ('pts_count', 'pts_count', 'int'),
        ('date', 'date', 'int'),
        ('media', 'media', 'flags.9?MessageMedia'),
        ('entities', 'entities', 'flags.7?Vector<MessageEntity>'),
        ('ttl_period', 'ttl_period', 'flags.25?int'),
    )

    def __init__(self, id: int, pts: int, pts_count: int, date: int, out: bool = None, media: 'TLObject' = None, entities: list = None, ttl_period: int = None):
        self.out = out
        self.id = id
        self.pts = pts
        self.pts_count = pts_count
        self.date = date
        self.media = media
        self.entities = entities
        self.ttl_period = ttl_period


@register
class DcOption(TLObject):
    """
    TL: dcOption  (0x18b7a10d)
    Type: DcOption

    ipv6: flags.0?true
    media_only: flags.1?true
    tcpo_only: flags.2?true
    cdn: flags.3?true
    static: flags.4?true
    id: int
    ip_address: string
    port: int
    secret: flags.10?bytes
    """
    CONSTRUCTOR_ID = 0x18b7a10d
    QUALNAME = 'dcOption'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('ipv6', 'ipv6', 'flags.0?true'),
        ('media_only', 'media_only', 'flags.1?true'),
        ('tcpo_only', 'tcpo_only', 'flags.2?true'),
        ('cdn', 'cdn', 'flags.3?true'),
        ('static', 'static', 'flags.4?true'),
        ('id', 'id', 'int'),
        ('ip_address', 'ip_address', 'string'),
        ('port', 'port', 'int'),
        ('secret', 'secret', 'flags.10?bytes'),
    )

    def __init__(self, id: int, ip_address: str, port: int, ipv6: bool = None, media_only: bool = None, tcpo_only: bool = None, cdn: bool = None, static: bool = None, secret: bytes = None):
        self.ipv6 = ipv6
        self.media_only = media_only
        self.tcpo_only = tcpo_only
        self.cdn = cdn
        self.static = static
        self.id = id
        self.ip_address = ip_address
        self.port = port
        self.secret = secret


@register
class Config(TLObject):
    """
    TL: config  (0x330b4067)
    Type: Config

    phonecalls_enabled: flags.1?true
    default_p2p_contacts: flags.3?true
    preload_featured_stickers: flags.4?true
    ignore_phone_entities: flags.5?true
    revoke_pm_inbox: flags.6?true
    blocked_mode: flags.8?true
    pfs_enabled: flags.13?true
    date: int
    expires: int
    test_mode: Bool
    this_dc: int
    dc_options: Vector<DcOption>
    dc_txt_domain_name: string
    chat_size_max: int
    megagroup_size_max: int
    forwarded_count_max: int
    online_update_period_ms: int
    offline_blur_timeout_ms: int
    offline_idle_timeout_ms: int
    online_cloud_timeout_ms: int
    notify_cloud_delay_ms: int
    notify_default_delay_ms: int
    push_chat_period_ms: int
    push_chat_limit: int
    saved_gifs_limit: int
    edit_time_limit: int
    revoke_time_limit: int
    revoke_pm_time_limit: int
    rating_e_decay: int
    stickers_recent_limit: int
    stickers_faved_limit: int
    channels_read_media_period: int
    tmp_sessions: flags.0?int
    pinned_dialogs_count_max: int
    pinned_infolder_count_max: int
    call_receive_timeout_ms: int
    call_ring_timeout_ms: int
    call_connect_timeout_ms: int
    call_packet_timeout_ms: int
    me_url_prefix: string
    autoupdate_url_prefix: flags.7?string
    gif_search_username: flags.9?string
    venue_search_username: flags.10?string
    img_search_username: flags.11?string
    static_maps_provider: flags.12?string
    caption_length_max: int
    message_length_max: int
    webfile_dc_id: int
    suggested_lang_code: flags.2?string
    lang_pack_version: flags.2?int
    base_lang_pack_version: flags.2?int
    schedule_period_foreground_ms: int
    schedule_period_background_ms: int
    schedule_period_background_delay_ms: int
    upload_chunk_size_kb: int
    download_chunk_size_kb: int
    """
    CONSTRUCTOR_ID = 0x330b4067
    QUALNAME = 'config'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('phonecalls_enabled', 'phonecalls_enabled', 'flags.1?true'),
        ('default_p2p_contacts', 'default_p2p_contacts', 'flags.3?true'),
        ('preload_featured_stickers', 'preload_featured_stickers', 'flags.4?true'),
        ('ignore_phone_entities', 'ignore_phone_entities', 'flags.5?true'),
        ('revoke_pm_inbox', 'revoke_pm_inbox', 'flags.6?true'),
        ('blocked_mode', 'blocked_mode', 'flags.8?true'),
        ('pfs_enabled', 'pfs_enabled', 'flags.13?true'),
        ('date', 'date', 'int'),
        ('expires', 'expires', 'int'),
        ('test_mode', 'test_mode', 'Bool'),
        ('this_dc', 'this_dc', 'int'),
        ('dc_options', 'dc_options', 'Vector<DcOption>'),
        ('dc_txt_domain_name', 'dc_txt_domain_name', 'string'),
        ('chat_size_max', 'chat_size_max', 'int'),
        ('megagroup_size_max', 'megagroup_size_max', 'int'),
        ('forwarded_count_max', 'forwarded_count_max', 'int'),
        ('online_update_period_ms', 'online_update_period_ms', 'int'),
        ('offline_blur_timeout_ms', 'offline_blur_timeout_ms', 'int'),
        ('offline_idle_timeout_ms', 'offline_idle_timeout_ms', 'int'),
        ('online_cloud_timeout_ms', 'online_cloud_timeout_ms', 'int'),
        ('notify_cloud_delay_ms', 'notify_cloud_delay_ms', 'int'),
        ('notify_default_delay_ms', 'notify_default_delay_ms', 'int'),
        ('push_chat_period_ms', 'push_chat_period_ms', 'int'),
        ('push_chat_limit', 'push_chat_limit', 'int'),
        ('saved_gifs_limit', 'saved_gifs_limit', 'int'),
        ('edit_time_limit', 'edit_time_limit', 'int'),
        ('revoke_time_limit', 'revoke_time_limit', 'int'),
        ('revoke_pm_time_limit', 'revoke_pm_time_limit', 'int'),
        ('rating_e_decay', 'rating_e_decay', 'int'),
        ('stickers_recent_limit', 'stickers_recent_limit', 'int'),
        ('stickers_faved_limit', 'stickers_faved_limit', 'int'),
        ('channels_read_media_period', 'channels_read_media_period', 'int'),
        ('tmp_sessions', 'tmp_sessions', 'flags.0?int'),
        ('pinned_dialogs_count_max', 'pinned_dialogs_count_max', 'int'),
        ('pinned_infolder_count_max', 'pinned_infolder_count_max', 'int'),
        ('call_receive_timeout_ms', 'call_receive_timeout_ms', 'int'),
        ('call_ring_timeout_ms', 'call_ring_timeout_ms', 'int'),
        ('call_connect_timeout_ms', 'call_connect_timeout_ms', 'int'),
        ('call_packet_timeout_ms', 'call_packet_timeout_ms', 'int'),
        ('me_url_prefix', 'me_url_prefix', 'string'),
        ('autoupdate_url_prefix', 'autoupdate_url_prefix', 'flags.7?string'),
        ('gif_search_username', 'gif_search_username', 'flags.9?string'),
        ('venue_search_username', 'venue_search_username', 'flags.10?string'),
        ('img_search_username', 'img_search_username', 'flags.11?string'),
        ('static_maps_provider', 'static_maps_provider', 'flags.12?string'),
        ('caption_length_max', 'caption_length_max', 'int'),
        ('message_length_max', 'message_length_max', 'int'),
        ('webfile_dc_id', 'webfile_dc_id', 'int'),
        ('suggested_lang_code', 'suggested_lang_code', 'flags.2?string'),
        ('lang_pack_version', 'lang_pack_version', 'flags.2?int'),
        ('base_lang_pack_version', 'base_lang_pack_version', 'flags.2?int'),
        ('schedule_period_foreground_ms', 'schedule_period_foreground_ms', 'int'),
        ('schedule_period_background_ms', 'schedule_period_background_ms', 'int'),
        ('schedule_period_background_delay_ms', 'schedule_period_background_delay_ms', 'int'),
        ('upload_chunk_size_kb', 'upload_chunk_size_kb', 'int'),
        ('download_chunk_size_kb', 'download_chunk_size_kb', 'int'),
    )

    def __init__(self, date: int, expires: int, test_mode: bool, this_dc: int, dc_options: list, dc_txt_domain_name: str, chat_size_max: int, megagroup_size_max: int, forwarded_count_max: int, online_update_period_ms: int, offline_blur_timeout_ms: int, offline_idle_timeout_ms: int, online_cloud_timeout_ms: int, notify_cloud_delay_ms: int, notify_default_delay_ms: int, push_chat_period_ms: int, push_chat_limit: int, saved_gifs_limit: int, edit_time_limit: int, revoke_time_limit: int, revoke_pm_time_limit: int, rating_e_decay: int, stickers_recent_limit: int, stickers_faved_limit: int, channels_read_media_period: int, pinned_dialogs_count_max: int, pinned_infolder_count_max: int, call_receive_timeout_ms: int, call_ring_timeout_ms: int, call_connect_timeout_ms: int, call_packet_timeout_ms: int, me_url_prefix: str, caption_length_max: int, message_length_max: int, webfile_dc_id: int, schedule_period_foreground_ms: int, schedule_period_background_ms: int, schedule_period_background_delay_ms: int, upload_chunk_size_kb: int, download_chunk_size_kb: int, phonecalls_enabled: bool = None, default_p2p_contacts: bool = None, preload_featured_stickers: bool = None, ignore_phone_entities: bool = None, revoke_pm_inbox: bool = None, blocked_mode: bool = None, pfs_enabled: bool = None, tmp_sessions: int = None, autoupdate_url_prefix: str = None, gif_search_username: str = None, venue_search_username: str = None, img_search_username: str = None, static_maps_provider: str = None, suggested_lang_code: str = None, lang_pack_version: int = None, base_lang_pack_version: int = None):
        self.phonecalls_enabled = phonecalls_enabled
        self.default_p2p_contacts = default_p2p_contacts
        self.preload_featured_stickers = preload_featured_stickers
        self.ignore_phone_entities = ignore_phone_entities
        self.revoke_pm_inbox = revoke_pm_inbox
        self.blocked_mode = blocked_mode
        self.pfs_enabled = pfs_enabled
        self.date = date
        self.expires = expires
        self.test_mode = test_mode
        self.this_dc = this_dc
        self.dc_options = dc_options
        self.dc_txt_domain_name = dc_txt_domain_name
        self.chat_size_max = chat_size_max
        self.megagroup_size_max = megagroup_size_max
        self.forwarded_count_max = forwarded_count_max
        self.online_update_period_ms = online_update_period_ms
        self.offline_blur_timeout_ms = offline_blur_timeout_ms
        self.offline_idle_timeout_ms = offline_idle_timeout_ms
        self.online_cloud_timeout_ms = online_cloud_timeout_ms
        self.notify_cloud_delay_ms = notify_cloud_delay_ms
        self.notify_default_delay_ms = notify_default_delay_ms
        self.push_chat_period_ms = push_chat_period_ms
        self.push_chat_limit = push_chat_limit
        self.saved_gifs_limit = saved_gifs_limit
        self.edit_time_limit = edit_time_limit
        self.revoke_time_limit = revoke_time_limit
        self.revoke_pm_time_limit = revoke_pm_time_limit
        self.rating_e_decay = rating_e_decay
        self.stickers_recent_limit = stickers_recent_limit
        self.stickers_faved_limit = stickers_faved_limit
        self.channels_read_media_period = channels_read_media_period
        self.tmp_sessions = tmp_sessions
        self.pinned_dialogs_count_max = pinned_dialogs_count_max
        self.pinned_infolder_count_max = pinned_infolder_count_max
        self.call_receive_timeout_ms = call_receive_timeout_ms
        self.call_ring_timeout_ms = call_ring_timeout_ms
        self.call_connect_timeout_ms = call_connect_timeout_ms
        self.call_packet_timeout_ms = call_packet_timeout_ms
        self.me_url_prefix = me_url_prefix
        self.autoupdate_url_prefix = autoupdate_url_prefix
        self.gif_search_username = gif_search_username
        self.venue_search_username = venue_search_username
        self.img_search_username = img_search_username
        self.static_maps_provider = static_maps_provider
        self.caption_length_max = caption_length_max
        self.message_length_max = message_length_max
        self.webfile_dc_id = webfile_dc_id
        self.suggested_lang_code = suggested_lang_code
        self.lang_pack_version = lang_pack_version
        self.base_lang_pack_version = base_lang_pack_version
        self.schedule_period_foreground_ms = schedule_period_foreground_ms
        self.schedule_period_background_ms = schedule_period_background_ms
        self.schedule_period_background_delay_ms = schedule_period_background_delay_ms
        self.upload_chunk_size_kb = upload_chunk_size_kb
        self.download_chunk_size_kb = download_chunk_size_kb


@register
class NearestDc(TLObject):
    """
    TL: nearestDc  (0x8e1a1775)
    Type: NearestDc

    country: string
    this_dc: int
    nearest_dc: int
    """
    CONSTRUCTOR_ID = 0x8e1a1775
    QUALNAME = 'nearestDc'
    _PARAMS = (
        ('country', 'country', 'string'),
        ('this_dc', 'this_dc', 'int'),
        ('nearest_dc', 'nearest_dc', 'int'),
    )

    def __init__(self, country: str, this_dc: int, nearest_dc: int):
        self.country = country
        self.this_dc = this_dc
        self.nearest_dc = nearest_dc


@register
class EncryptedChatEmpty(TLObject):
    """
    TL: encryptedChatEmpty  (0xab7ec0a0)
    Type: EncryptedChat

    id: int
    """
    CONSTRUCTOR_ID = 0xab7ec0a0
    QUALNAME = 'encryptedChatEmpty'
    _PARAMS = (
        ('id', 'id', 'int'),
    )

    def __init__(self, id: int):
        self.id = id


@register
class EncryptedChatWaiting(TLObject):
    """
    TL: encryptedChatWaiting  (0x66b25953)
    Type: EncryptedChat

    id: int
    access_hash: long
    date: int
    admin_id: long
    participant_id: long
    """
    CONSTRUCTOR_ID = 0x66b25953
    QUALNAME = 'encryptedChatWaiting'
    _PARAMS = (
        ('id', 'id', 'int'),
        ('access_hash', 'access_hash', 'long'),
        ('date', 'date', 'int'),
        ('admin_id', 'admin_id', 'long'),
        ('participant_id', 'participant_id', 'long'),
    )

    def __init__(self, id: int, access_hash: int, date: int, admin_id: int, participant_id: int):
        self.id = id
        self.access_hash = access_hash
        self.date = date
        self.admin_id = admin_id
        self.participant_id = participant_id


@register
class EncryptedChatRequested(TLObject):
    """
    TL: encryptedChatRequested  (0x48f1d94c)
    Type: EncryptedChat

    folder_id: flags.0?int
    id: int
    access_hash: long
    date: int
    admin_id: long
    participant_id: long
    g_a: bytes
    """
    CONSTRUCTOR_ID = 0x48f1d94c
    QUALNAME = 'encryptedChatRequested'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('folder_id', 'folder_id', 'flags.0?int'),
        ('id', 'id', 'int'),
        ('access_hash', 'access_hash', 'long'),
        ('date', 'date', 'int'),
        ('admin_id', 'admin_id', 'long'),
        ('participant_id', 'participant_id', 'long'),
        ('g_a', 'g_a', 'bytes'),
    )

    def __init__(self, id: int, access_hash: int, date: int, admin_id: int, participant_id: int, g_a: bytes, folder_id: int = None):
        self.folder_id = folder_id
        self.id = id
        self.access_hash = access_hash
        self.date = date
        self.admin_id = admin_id
        self.participant_id = participant_id
        self.g_a = g_a


@register
class EncryptedChat(TLObject):
    """
    TL: encryptedChat  (0x61f0d4c7)
    Type: EncryptedChat

    id: int
    access_hash: long
    date: int
    admin_id: long
    participant_id: long
    g_a_or_b: bytes
    key_fingerprint: long
    """
    CONSTRUCTOR_ID = 0x61f0d4c7
    QUALNAME = 'encryptedChat'
    _PARAMS = (
        ('id', 'id', 'int'),
        ('access_hash', 'access_hash', 'long'),
        ('date', 'date', 'int'),
        ('admin_id', 'admin_id', 'long'),
        ('participant_id', 'participant_id', 'long'),
        ('g_a_or_b', 'g_a_or_b', 'bytes'),
        ('key_fingerprint', 'key_fingerprint', 'long'),
    )

    def __init__(self, id: int, access_hash: int, date: int, admin_id: int, participant_id: int, g_a_or_b: bytes, key_fingerprint: int):
        self.id = id
        self.access_hash = access_hash
        self.date = date
        self.admin_id = admin_id
        self.participant_id = participant_id
        self.g_a_or_b = g_a_or_b
        self.key_fingerprint = key_fingerprint


@register
class EncryptedChatDiscarded(TLObject):
    """
    TL: encryptedChatDiscarded  (0x1e1c7c45)
    Type: EncryptedChat

    history_deleted: flags.0?true
    id: int
    """
    CONSTRUCTOR_ID = 0x1e1c7c45
    QUALNAME = 'encryptedChatDiscarded'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('history_deleted', 'history_deleted', 'flags.0?true'),
        ('id', 'id', 'int'),
    )

    def __init__(self, id: int, history_deleted: bool = None):
        self.history_deleted = history_deleted
        self.id = id


@register
class InputEncryptedChat(TLObject):
    """
    TL: inputEncryptedChat  (0xf141b5e1)
    Type: InputEncryptedChat

    chat_id: int
    access_hash: long
    """
    CONSTRUCTOR_ID = 0xf141b5e1
    QUALNAME = 'inputEncryptedChat'
    _PARAMS = (
        ('chat_id', 'chat_id', 'int'),
        ('access_hash', 'access_hash', 'long'),
    )

    def __init__(self, chat_id: int, access_hash: int):
        self.chat_id = chat_id
        self.access_hash = access_hash


@register
class EncryptedFileEmpty(TLObject):
    """
    TL: encryptedFileEmpty  (0xc21f497e)
    Type: EncryptedFile
    """
    CONSTRUCTOR_ID = 0xc21f497e
    QUALNAME = 'encryptedFileEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class EncryptedFile(TLObject):
    """
    TL: encryptedFile  (0x4a70994c)
    Type: EncryptedFile

    id: long
    access_hash: long
    size: int
    dc_id: int
    key_fingerprint: int
    """
    CONSTRUCTOR_ID = 0x4a70994c
    QUALNAME = 'encryptedFile'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('size', 'size', 'int'),
        ('dc_id', 'dc_id', 'int'),
        ('key_fingerprint', 'key_fingerprint', 'int'),
    )

    def __init__(self, id: int, access_hash: int, size: int, dc_id: int, key_fingerprint: int):
        self.id = id
        self.access_hash = access_hash
        self.size = size
        self.dc_id = dc_id
        self.key_fingerprint = key_fingerprint


@register
class InputEncryptedFileEmpty(TLObject):
    """
    TL: inputEncryptedFileEmpty  (0x1837c364)
    Type: InputEncryptedFile
    """
    CONSTRUCTOR_ID = 0x1837c364
    QUALNAME = 'inputEncryptedFileEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputEncryptedFileUploaded(TLObject):
    """
    TL: inputEncryptedFileUploaded  (0x64bd0306)
    Type: InputEncryptedFile

    id: long
    parts: int
    md5_checksum: string
    key_fingerprint: int
    """
    CONSTRUCTOR_ID = 0x64bd0306
    QUALNAME = 'inputEncryptedFileUploaded'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('parts', 'parts', 'int'),
        ('md5_checksum', 'md5_checksum', 'string'),
        ('key_fingerprint', 'key_fingerprint', 'int'),
    )

    def __init__(self, id: int, parts: int, md5_checksum: str, key_fingerprint: int):
        self.id = id
        self.parts = parts
        self.md5_checksum = md5_checksum
        self.key_fingerprint = key_fingerprint


@register
class InputEncryptedFile(TLObject):
    """
    TL: inputEncryptedFile  (0x5a17b5e5)
    Type: InputEncryptedFile

    id: long
    access_hash: long
    """
    CONSTRUCTOR_ID = 0x5a17b5e5
    QUALNAME = 'inputEncryptedFile'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
    )

    def __init__(self, id: int, access_hash: int):
        self.id = id
        self.access_hash = access_hash


@register
class InputEncryptedFileBigUploaded(TLObject):
    """
    TL: inputEncryptedFileBigUploaded  (0x2dc173c8)
    Type: InputEncryptedFile

    id: long
    parts: int
    key_fingerprint: int
    """
    CONSTRUCTOR_ID = 0x2dc173c8
    QUALNAME = 'inputEncryptedFileBigUploaded'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('parts', 'parts', 'int'),
        ('key_fingerprint', 'key_fingerprint', 'int'),
    )

    def __init__(self, id: int, parts: int, key_fingerprint: int):
        self.id = id
        self.parts = parts
        self.key_fingerprint = key_fingerprint


@register
class EncryptedMessage(TLObject):
    """
    TL: encryptedMessage  (0xed18c118)
    Type: EncryptedMessage

    random_id: long
    chat_id: int
    date: int
    bytes: bytes
    file: EncryptedFile
    """
    CONSTRUCTOR_ID = 0xed18c118
    QUALNAME = 'encryptedMessage'
    _PARAMS = (
        ('random_id', 'random_id', 'long'),
        ('chat_id', 'chat_id', 'int'),
        ('date', 'date', 'int'),
        ('bytes', 'bytes', 'bytes'),
        ('file', 'file', 'EncryptedFile'),
    )

    def __init__(self, random_id: int, chat_id: int, date: int, bytes: bytes, file: 'TLObject'):
        self.random_id = random_id
        self.chat_id = chat_id
        self.date = date
        self.bytes = bytes
        self.file = file


@register
class EncryptedMessageService(TLObject):
    """
    TL: encryptedMessageService  (0x23734b06)
    Type: EncryptedMessage

    random_id: long
    chat_id: int
    date: int
    bytes: bytes
    """
    CONSTRUCTOR_ID = 0x23734b06
    QUALNAME = 'encryptedMessageService'
    _PARAMS = (
        ('random_id', 'random_id', 'long'),
        ('chat_id', 'chat_id', 'int'),
        ('date', 'date', 'int'),
        ('bytes', 'bytes', 'bytes'),
    )

    def __init__(self, random_id: int, chat_id: int, date: int, bytes: bytes):
        self.random_id = random_id
        self.chat_id = chat_id
        self.date = date
        self.bytes = bytes


@register
class InputDocumentEmpty(TLObject):
    """
    TL: inputDocumentEmpty  (0x72f0eaae)
    Type: InputDocument
    """
    CONSTRUCTOR_ID = 0x72f0eaae
    QUALNAME = 'inputDocumentEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputDocument(TLObject):
    """
    TL: inputDocument  (0x1abfb575)
    Type: InputDocument

    id: long
    access_hash: long
    file_reference: bytes
    """
    CONSTRUCTOR_ID = 0x1abfb575
    QUALNAME = 'inputDocument'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('file_reference', 'file_reference', 'bytes'),
    )

    def __init__(self, id: int, access_hash: int, file_reference: bytes):
        self.id = id
        self.access_hash = access_hash
        self.file_reference = file_reference


@register
class DocumentEmpty(TLObject):
    """
    TL: documentEmpty  (0x36f8c871)
    Type: Document

    id: long
    """
    CONSTRUCTOR_ID = 0x36f8c871
    QUALNAME = 'documentEmpty'
    _PARAMS = (
        ('id', 'id', 'long'),
    )

    def __init__(self, id: int):
        self.id = id


@register
class Document(TLObject):
    """
    TL: document  (0x1e87342b)
    Type: Document

    id: long
    access_hash: long
    file_reference: bytes
    date: int
    mime_type: string
    size: int
    thumbs: flags.0?Vector<PhotoSize>
    video_thumbs: flags.1?Vector<VideoSize>
    dc_id: int
    attributes: Vector<DocumentAttribute>
    """
    CONSTRUCTOR_ID = 0x1e87342b
    QUALNAME = 'document'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('file_reference', 'file_reference', 'bytes'),
        ('date', 'date', 'int'),
        ('mime_type', 'mime_type', 'string'),
        ('size', 'size', 'int'),
        ('thumbs', 'thumbs', 'flags.0?Vector<PhotoSize>'),
        ('video_thumbs', 'video_thumbs', 'flags.1?Vector<VideoSize>'),
        ('dc_id', 'dc_id', 'int'),
        ('attributes', 'attributes', 'Vector<DocumentAttribute>'),
    )

    def __init__(self, id: int, access_hash: int, file_reference: bytes, date: int, mime_type: str, size: int, dc_id: int, attributes: list, thumbs: list = None, video_thumbs: list = None):
        self.id = id
        self.access_hash = access_hash
        self.file_reference = file_reference
        self.date = date
        self.mime_type = mime_type
        self.size = size
        self.thumbs = thumbs
        self.video_thumbs = video_thumbs
        self.dc_id = dc_id
        self.attributes = attributes


@register
class AltDocument(TLObject):
    """
    TL: document  (0x87232bc7)
    Type: Document

    id: long
    access_hash: long
    date: int
    mime_type: string
    size: int
    thumb: PhotoSize
    dc_id: int
    version: int
    attributes: Vector<DocumentAttribute>
    """
    CONSTRUCTOR_ID = 0x87232bc7
    QUALNAME = 'document'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('date', 'date', 'int'),
        ('mime_type', 'mime_type', 'string'),
        ('size', 'size', 'int'),
        ('thumb', 'thumb', 'PhotoSize'),
        ('dc_id', 'dc_id', 'int'),
        ('version', 'version', 'int'),
        ('attributes', 'attributes', 'Vector<DocumentAttribute>'),
    )

    def __init__(self, id: int, access_hash: int, date: int, mime_type: str, size: int, thumb: 'TLObject', dc_id: int, version: int, attributes: list):
        self.id = id
        self.access_hash = access_hash
        self.date = date
        self.mime_type = mime_type
        self.size = size
        self.thumb = thumb
        self.dc_id = dc_id
        self.version = version
        self.attributes = attributes


@register
class AltAltDocument(TLObject):
    """
    TL: document  (0x8fd4c4d8)
    Type: Document

    id: long
    access_hash: long
    file_reference: bytes
    date: int
    mime_type: string
    size: long
    thumbs: flags.0?Vector<PhotoSize>
    video_thumbs: flags.1?Vector<VideoSize>
    dc_id: int
    attributes: Vector<DocumentAttribute>
    """
    CONSTRUCTOR_ID = 0x8fd4c4d8
    QUALNAME = 'document'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('file_reference', 'file_reference', 'bytes'),
        ('date', 'date', 'int'),
        ('mime_type', 'mime_type', 'string'),
        ('size', 'size', 'long'),
        ('thumbs', 'thumbs', 'flags.0?Vector<PhotoSize>'),
        ('video_thumbs', 'video_thumbs', 'flags.1?Vector<VideoSize>'),
        ('dc_id', 'dc_id', 'int'),
        ('attributes', 'attributes', 'Vector<DocumentAttribute>'),
    )

    def __init__(self, id: int, access_hash: int, file_reference: bytes, date: int, mime_type: str, size: int, dc_id: int, attributes: list, thumbs: list = None, video_thumbs: list = None):
        self.id = id
        self.access_hash = access_hash
        self.file_reference = file_reference
        self.date = date
        self.mime_type = mime_type
        self.size = size
        self.thumbs = thumbs
        self.video_thumbs = video_thumbs
        self.dc_id = dc_id
        self.attributes = attributes


@register
class NotifyPeer(TLObject):
    """
    TL: notifyPeer  (0x9fd40bd8)
    Type: NotifyPeer

    peer: Peer
    """
    CONSTRUCTOR_ID = 0x9fd40bd8
    QUALNAME = 'notifyPeer'
    _PARAMS = (
        ('peer', 'peer', 'Peer'),
    )

    def __init__(self, peer: 'TLObject'):
        self.peer = peer


@register
class NotifyUsers(TLObject):
    """
    TL: notifyUsers  (0xb4c83b4c)
    Type: NotifyPeer
    """
    CONSTRUCTOR_ID = 0xb4c83b4c
    QUALNAME = 'notifyUsers'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class NotifyChats(TLObject):
    """
    TL: notifyChats  (0xc007cec3)
    Type: NotifyPeer
    """
    CONSTRUCTOR_ID = 0xc007cec3
    QUALNAME = 'notifyChats'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class NotifyBroadcasts(TLObject):
    """
    TL: notifyBroadcasts  (0xd612e8ef)
    Type: NotifyPeer
    """
    CONSTRUCTOR_ID = 0xd612e8ef
    QUALNAME = 'notifyBroadcasts'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SendMessageTypingAction(TLObject):
    """
    TL: sendMessageTypingAction  (0x16bf744e)
    Type: SendMessageAction
    """
    CONSTRUCTOR_ID = 0x16bf744e
    QUALNAME = 'sendMessageTypingAction'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SendMessageCancelAction(TLObject):
    """
    TL: sendMessageCancelAction  (0xfd5ec8f5)
    Type: SendMessageAction
    """
    CONSTRUCTOR_ID = 0xfd5ec8f5
    QUALNAME = 'sendMessageCancelAction'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SendMessageRecordVideoAction(TLObject):
    """
    TL: sendMessageRecordVideoAction  (0xa187d66f)
    Type: SendMessageAction
    """
    CONSTRUCTOR_ID = 0xa187d66f
    QUALNAME = 'sendMessageRecordVideoAction'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SendMessageUploadVideoAction(TLObject):
    """
    TL: sendMessageUploadVideoAction  (0xe9763aec)
    Type: SendMessageAction

    progress: int
    """
    CONSTRUCTOR_ID = 0xe9763aec
    QUALNAME = 'sendMessageUploadVideoAction'
    _PARAMS = (
        ('progress', 'progress', 'int'),
    )

    def __init__(self, progress: int):
        self.progress = progress


@register
class SendMessageRecordAudioAction(TLObject):
    """
    TL: sendMessageRecordAudioAction  (0xd52f73f7)
    Type: SendMessageAction
    """
    CONSTRUCTOR_ID = 0xd52f73f7
    QUALNAME = 'sendMessageRecordAudioAction'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SendMessageUploadAudioAction(TLObject):
    """
    TL: sendMessageUploadAudioAction  (0xf351d7ab)
    Type: SendMessageAction

    progress: int
    """
    CONSTRUCTOR_ID = 0xf351d7ab
    QUALNAME = 'sendMessageUploadAudioAction'
    _PARAMS = (
        ('progress', 'progress', 'int'),
    )

    def __init__(self, progress: int):
        self.progress = progress


@register
class SendMessageUploadPhotoAction(TLObject):
    """
    TL: sendMessageUploadPhotoAction  (0xd1d34a26)
    Type: SendMessageAction

    progress: int
    """
    CONSTRUCTOR_ID = 0xd1d34a26
    QUALNAME = 'sendMessageUploadPhotoAction'
    _PARAMS = (
        ('progress', 'progress', 'int'),
    )

    def __init__(self, progress: int):
        self.progress = progress


@register
class SendMessageUploadDocumentAction(TLObject):
    """
    TL: sendMessageUploadDocumentAction  (0xaa0cd9e4)
    Type: SendMessageAction

    progress: int
    """
    CONSTRUCTOR_ID = 0xaa0cd9e4
    QUALNAME = 'sendMessageUploadDocumentAction'
    _PARAMS = (
        ('progress', 'progress', 'int'),
    )

    def __init__(self, progress: int):
        self.progress = progress


@register
class SendMessageGeoLocationAction(TLObject):
    """
    TL: sendMessageGeoLocationAction  (0x176f8ba1)
    Type: SendMessageAction
    """
    CONSTRUCTOR_ID = 0x176f8ba1
    QUALNAME = 'sendMessageGeoLocationAction'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SendMessageChooseContactAction(TLObject):
    """
    TL: sendMessageChooseContactAction  (0x628cbc6f)
    Type: SendMessageAction
    """
    CONSTRUCTOR_ID = 0x628cbc6f
    QUALNAME = 'sendMessageChooseContactAction'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SendMessageGamePlayAction(TLObject):
    """
    TL: sendMessageGamePlayAction  (0xdd6a8f48)
    Type: SendMessageAction
    """
    CONSTRUCTOR_ID = 0xdd6a8f48
    QUALNAME = 'sendMessageGamePlayAction'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SendMessageRecordRoundAction(TLObject):
    """
    TL: sendMessageRecordRoundAction  (0x88f27fbc)
    Type: SendMessageAction
    """
    CONSTRUCTOR_ID = 0x88f27fbc
    QUALNAME = 'sendMessageRecordRoundAction'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SendMessageUploadRoundAction(TLObject):
    """
    TL: sendMessageUploadRoundAction  (0x243e1c66)
    Type: SendMessageAction

    progress: int
    """
    CONSTRUCTOR_ID = 0x243e1c66
    QUALNAME = 'sendMessageUploadRoundAction'
    _PARAMS = (
        ('progress', 'progress', 'int'),
    )

    def __init__(self, progress: int):
        self.progress = progress


@register
class SpeakingInGroupCallAction(TLObject):
    """
    TL: speakingInGroupCallAction  (0xd92c2285)
    Type: SendMessageAction
    """
    CONSTRUCTOR_ID = 0xd92c2285
    QUALNAME = 'speakingInGroupCallAction'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SendMessageHistoryImportAction(TLObject):
    """
    TL: sendMessageHistoryImportAction  (0xdbda9246)
    Type: SendMessageAction

    progress: int
    """
    CONSTRUCTOR_ID = 0xdbda9246
    QUALNAME = 'sendMessageHistoryImportAction'
    _PARAMS = (
        ('progress', 'progress', 'int'),
    )

    def __init__(self, progress: int):
        self.progress = progress


@register
class SendMessageChooseStickerAction(TLObject):
    """
    TL: sendMessageChooseStickerAction  (0xb05ac6b1)
    Type: SendMessageAction
    """
    CONSTRUCTOR_ID = 0xb05ac6b1
    QUALNAME = 'sendMessageChooseStickerAction'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SendMessageEmojiInteraction(TLObject):
    """
    TL: sendMessageEmojiInteraction  (0x6a3233b6)
    Type: SendMessageAction

    emoticon: string
    interaction: DataJSON
    """
    CONSTRUCTOR_ID = 0x6a3233b6
    QUALNAME = 'sendMessageEmojiInteraction'
    _PARAMS = (
        ('emoticon', 'emoticon', 'string'),
        ('interaction', 'interaction', 'DataJSON'),
    )

    def __init__(self, emoticon: str, interaction: 'TLObject'):
        self.emoticon = emoticon
        self.interaction = interaction


@register
class SendMessageEmojiInteractionSeen(TLObject):
    """
    TL: sendMessageEmojiInteractionSeen  (0xb665902e)
    Type: SendMessageAction

    emoticon: string
    """
    CONSTRUCTOR_ID = 0xb665902e
    QUALNAME = 'sendMessageEmojiInteractionSeen'
    _PARAMS = (
        ('emoticon', 'emoticon', 'string'),
    )

    def __init__(self, emoticon: str):
        self.emoticon = emoticon


@register
class InputPrivacyKeyStatusTimestamp(TLObject):
    """
    TL: inputPrivacyKeyStatusTimestamp  (0x4f96cb18)
    Type: InputPrivacyKey
    """
    CONSTRUCTOR_ID = 0x4f96cb18
    QUALNAME = 'inputPrivacyKeyStatusTimestamp'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputPrivacyKeyChatInvite(TLObject):
    """
    TL: inputPrivacyKeyChatInvite  (0xbdfb0426)
    Type: InputPrivacyKey
    """
    CONSTRUCTOR_ID = 0xbdfb0426
    QUALNAME = 'inputPrivacyKeyChatInvite'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputPrivacyKeyPhoneCall(TLObject):
    """
    TL: inputPrivacyKeyPhoneCall  (0xfabadc5f)
    Type: InputPrivacyKey
    """
    CONSTRUCTOR_ID = 0xfabadc5f
    QUALNAME = 'inputPrivacyKeyPhoneCall'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputPrivacyKeyPhoneP2P(TLObject):
    """
    TL: inputPrivacyKeyPhoneP2P  (0xdb9e70d2)
    Type: InputPrivacyKey
    """
    CONSTRUCTOR_ID = 0xdb9e70d2
    QUALNAME = 'inputPrivacyKeyPhoneP2P'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputPrivacyKeyForwards(TLObject):
    """
    TL: inputPrivacyKeyForwards  (0xa4dd4c08)
    Type: InputPrivacyKey
    """
    CONSTRUCTOR_ID = 0xa4dd4c08
    QUALNAME = 'inputPrivacyKeyForwards'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputPrivacyKeyProfilePhoto(TLObject):
    """
    TL: inputPrivacyKeyProfilePhoto  (0x5719bacc)
    Type: InputPrivacyKey
    """
    CONSTRUCTOR_ID = 0x5719bacc
    QUALNAME = 'inputPrivacyKeyProfilePhoto'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputPrivacyKeyPhoneNumber(TLObject):
    """
    TL: inputPrivacyKeyPhoneNumber  (0x0352dafa)
    Type: InputPrivacyKey
    """
    CONSTRUCTOR_ID = 0x0352dafa
    QUALNAME = 'inputPrivacyKeyPhoneNumber'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputPrivacyKeyAddedByPhone(TLObject):
    """
    TL: inputPrivacyKeyAddedByPhone  (0xd1219bdd)
    Type: InputPrivacyKey
    """
    CONSTRUCTOR_ID = 0xd1219bdd
    QUALNAME = 'inputPrivacyKeyAddedByPhone'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class PrivacyKeyStatusTimestamp(TLObject):
    """
    TL: privacyKeyStatusTimestamp  (0xbc2eab30)
    Type: PrivacyKey
    """
    CONSTRUCTOR_ID = 0xbc2eab30
    QUALNAME = 'privacyKeyStatusTimestamp'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class PrivacyKeyChatInvite(TLObject):
    """
    TL: privacyKeyChatInvite  (0x500e6dfa)
    Type: PrivacyKey
    """
    CONSTRUCTOR_ID = 0x500e6dfa
    QUALNAME = 'privacyKeyChatInvite'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class PrivacyKeyPhoneCall(TLObject):
    """
    TL: privacyKeyPhoneCall  (0x3d662b7b)
    Type: PrivacyKey
    """
    CONSTRUCTOR_ID = 0x3d662b7b
    QUALNAME = 'privacyKeyPhoneCall'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class PrivacyKeyPhoneP2P(TLObject):
    """
    TL: privacyKeyPhoneP2P  (0x39491cc8)
    Type: PrivacyKey
    """
    CONSTRUCTOR_ID = 0x39491cc8
    QUALNAME = 'privacyKeyPhoneP2P'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class PrivacyKeyForwards(TLObject):
    """
    TL: privacyKeyForwards  (0x69ec56a3)
    Type: PrivacyKey
    """
    CONSTRUCTOR_ID = 0x69ec56a3
    QUALNAME = 'privacyKeyForwards'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class PrivacyKeyProfilePhoto(TLObject):
    """
    TL: privacyKeyProfilePhoto  (0x96151fed)
    Type: PrivacyKey
    """
    CONSTRUCTOR_ID = 0x96151fed
    QUALNAME = 'privacyKeyProfilePhoto'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class PrivacyKeyPhoneNumber(TLObject):
    """
    TL: privacyKeyPhoneNumber  (0xd19ae46d)
    Type: PrivacyKey
    """
    CONSTRUCTOR_ID = 0xd19ae46d
    QUALNAME = 'privacyKeyPhoneNumber'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class PrivacyKeyAddedByPhone(TLObject):
    """
    TL: privacyKeyAddedByPhone  (0x42ffd42b)
    Type: PrivacyKey
    """
    CONSTRUCTOR_ID = 0x42ffd42b
    QUALNAME = 'privacyKeyAddedByPhone'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputPrivacyValueAllowContacts(TLObject):
    """
    TL: inputPrivacyValueAllowContacts  (0x0d09e07b)
    Type: InputPrivacyRule
    """
    CONSTRUCTOR_ID = 0x0d09e07b
    QUALNAME = 'inputPrivacyValueAllowContacts'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputPrivacyValueAllowAll(TLObject):
    """
    TL: inputPrivacyValueAllowAll  (0x184b35ce)
    Type: InputPrivacyRule
    """
    CONSTRUCTOR_ID = 0x184b35ce
    QUALNAME = 'inputPrivacyValueAllowAll'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputPrivacyValueAllowUsers(TLObject):
    """
    TL: inputPrivacyValueAllowUsers  (0x131cc67f)
    Type: InputPrivacyRule

    users: Vector<InputUser>
    """
    CONSTRUCTOR_ID = 0x131cc67f
    QUALNAME = 'inputPrivacyValueAllowUsers'
    _PARAMS = (
        ('users', 'users', 'Vector<InputUser>'),
    )

    def __init__(self, users: list):
        self.users = users


@register
class InputPrivacyValueDisallowContacts(TLObject):
    """
    TL: inputPrivacyValueDisallowContacts  (0x0ba52007)
    Type: InputPrivacyRule
    """
    CONSTRUCTOR_ID = 0x0ba52007
    QUALNAME = 'inputPrivacyValueDisallowContacts'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputPrivacyValueDisallowAll(TLObject):
    """
    TL: inputPrivacyValueDisallowAll  (0xd66b66c9)
    Type: InputPrivacyRule
    """
    CONSTRUCTOR_ID = 0xd66b66c9
    QUALNAME = 'inputPrivacyValueDisallowAll'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputPrivacyValueDisallowUsers(TLObject):
    """
    TL: inputPrivacyValueDisallowUsers  (0x90110467)
    Type: InputPrivacyRule

    users: Vector<InputUser>
    """
    CONSTRUCTOR_ID = 0x90110467
    QUALNAME = 'inputPrivacyValueDisallowUsers'
    _PARAMS = (
        ('users', 'users', 'Vector<InputUser>'),
    )

    def __init__(self, users: list):
        self.users = users


@register
class InputPrivacyValueAllowChatParticipants(TLObject):
    """
    TL: inputPrivacyValueAllowChatParticipants  (0x840649cf)
    Type: InputPrivacyRule

    chats: Vector<long>
    """
    CONSTRUCTOR_ID = 0x840649cf
    QUALNAME = 'inputPrivacyValueAllowChatParticipants'
    _PARAMS = (
        ('chats', 'chats', 'Vector<long>'),
    )

    def __init__(self, chats: list):
        self.chats = chats


@register
class InputPrivacyValueDisallowChatParticipants(TLObject):
    """
    TL: inputPrivacyValueDisallowChatParticipants  (0xe94f0f86)
    Type: InputPrivacyRule

    chats: Vector<long>
    """
    CONSTRUCTOR_ID = 0xe94f0f86
    QUALNAME = 'inputPrivacyValueDisallowChatParticipants'
    _PARAMS = (
        ('chats', 'chats', 'Vector<long>'),
    )

    def __init__(self, chats: list):
        self.chats = chats


@register
class PrivacyValueAllowContacts(TLObject):
    """
    TL: privacyValueAllowContacts  (0xfffe1bac)
    Type: PrivacyRule
    """
    CONSTRUCTOR_ID = 0xfffe1bac
    QUALNAME = 'privacyValueAllowContacts'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class PrivacyValueAllowAll(TLObject):
    """
    TL: privacyValueAllowAll  (0x65427b82)
    Type: PrivacyRule
    """
    CONSTRUCTOR_ID = 0x65427b82
    QUALNAME = 'privacyValueAllowAll'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class PrivacyValueAllowUsers(TLObject):
    """
    TL: privacyValueAllowUsers  (0xb8905fb2)
    Type: PrivacyRule

    users: Vector<long>
    """
    CONSTRUCTOR_ID = 0xb8905fb2
    QUALNAME = 'privacyValueAllowUsers'
    _PARAMS = (
        ('users', 'users', 'Vector<long>'),
    )

    def __init__(self, users: list):
        self.users = users


@register
class PrivacyValueDisallowContacts(TLObject):
    """
    TL: privacyValueDisallowContacts  (0xf888fa1a)
    Type: PrivacyRule
    """
    CONSTRUCTOR_ID = 0xf888fa1a
    QUALNAME = 'privacyValueDisallowContacts'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class PrivacyValueDisallowAll(TLObject):
    """
    TL: privacyValueDisallowAll  (0x8b73e763)
    Type: PrivacyRule
    """
    CONSTRUCTOR_ID = 0x8b73e763
    QUALNAME = 'privacyValueDisallowAll'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class PrivacyValueDisallowUsers(TLObject):
    """
    TL: privacyValueDisallowUsers  (0xe4621141)
    Type: PrivacyRule

    users: Vector<long>
    """
    CONSTRUCTOR_ID = 0xe4621141
    QUALNAME = 'privacyValueDisallowUsers'
    _PARAMS = (
        ('users', 'users', 'Vector<long>'),
    )

    def __init__(self, users: list):
        self.users = users


@register
class PrivacyValueAllowChatParticipants(TLObject):
    """
    TL: privacyValueAllowChatParticipants  (0x6b134e8e)
    Type: PrivacyRule

    chats: Vector<long>
    """
    CONSTRUCTOR_ID = 0x6b134e8e
    QUALNAME = 'privacyValueAllowChatParticipants'
    _PARAMS = (
        ('chats', 'chats', 'Vector<long>'),
    )

    def __init__(self, chats: list):
        self.chats = chats


@register
class PrivacyValueDisallowChatParticipants(TLObject):
    """
    TL: privacyValueDisallowChatParticipants  (0x41c87565)
    Type: PrivacyRule

    chats: Vector<long>
    """
    CONSTRUCTOR_ID = 0x41c87565
    QUALNAME = 'privacyValueDisallowChatParticipants'
    _PARAMS = (
        ('chats', 'chats', 'Vector<long>'),
    )

    def __init__(self, chats: list):
        self.chats = chats


@register
class AccountDaysTTL(TLObject):
    """
    TL: accountDaysTTL  (0xb8d0afdf)
    Type: AccountDaysTTL

    days: int
    """
    CONSTRUCTOR_ID = 0xb8d0afdf
    QUALNAME = 'accountDaysTTL'
    _PARAMS = (
        ('days', 'days', 'int'),
    )

    def __init__(self, days: int):
        self.days = days


@register
class DocumentAttributeImageSize(TLObject):
    """
    TL: documentAttributeImageSize  (0x6c37c15c)
    Type: DocumentAttribute

    w: int
    h: int
    """
    CONSTRUCTOR_ID = 0x6c37c15c
    QUALNAME = 'documentAttributeImageSize'
    _PARAMS = (
        ('w', 'w', 'int'),
        ('h', 'h', 'int'),
    )

    def __init__(self, w: int, h: int):
        self.w = w
        self.h = h


@register
class DocumentAttributeAnimated(TLObject):
    """
    TL: documentAttributeAnimated  (0x11b58939)
    Type: DocumentAttribute
    """
    CONSTRUCTOR_ID = 0x11b58939
    QUALNAME = 'documentAttributeAnimated'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class DocumentAttributeSticker(TLObject):
    """
    TL: documentAttributeSticker  (0x6319d612)
    Type: DocumentAttribute

    mask: flags.1?true
    alt: string
    stickerset: InputStickerSet
    mask_coords: flags.0?MaskCoords
    """
    CONSTRUCTOR_ID = 0x6319d612
    QUALNAME = 'documentAttributeSticker'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('mask', 'mask', 'flags.1?true'),
        ('alt', 'alt', 'string'),
        ('stickerset', 'stickerset', 'InputStickerSet'),
        ('mask_coords', 'mask_coords', 'flags.0?MaskCoords'),
    )

    def __init__(self, alt: str, stickerset: 'TLObject', mask: bool = None, mask_coords: 'TLObject' = None):
        self.mask = mask
        self.alt = alt
        self.stickerset = stickerset
        self.mask_coords = mask_coords


@register
class DocumentAttributeVideo(TLObject):
    """
    TL: documentAttributeVideo  (0x0ef02ce6)
    Type: DocumentAttribute

    round_message: flags.0?true
    supports_streaming: flags.1?true
    duration: int
    w: int
    h: int
    """
    CONSTRUCTOR_ID = 0x0ef02ce6
    QUALNAME = 'documentAttributeVideo'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('round_message', 'round_message', 'flags.0?true'),
        ('supports_streaming', 'supports_streaming', 'flags.1?true'),
        ('duration', 'duration', 'int'),
        ('w', 'w', 'int'),
        ('h', 'h', 'int'),
    )

    def __init__(self, duration: int, w: int, h: int, round_message: bool = None, supports_streaming: bool = None):
        self.round_message = round_message
        self.supports_streaming = supports_streaming
        self.duration = duration
        self.w = w
        self.h = h


@register
class DocumentAttributeAudio(TLObject):
    """
    TL: documentAttributeAudio  (0x9852f9c6)
    Type: DocumentAttribute

    voice: flags.10?true
    duration: int
    title: flags.0?string
    performer: flags.1?string
    waveform: flags.2?bytes
    """
    CONSTRUCTOR_ID = 0x9852f9c6
    QUALNAME = 'documentAttributeAudio'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('voice', 'voice', 'flags.10?true'),
        ('duration', 'duration', 'int'),
        ('title', 'title', 'flags.0?string'),
        ('performer', 'performer', 'flags.1?string'),
        ('waveform', 'waveform', 'flags.2?bytes'),
    )

    def __init__(self, duration: int, voice: bool = None, title: str = None, performer: str = None, waveform: bytes = None):
        self.voice = voice
        self.duration = duration
        self.title = title
        self.performer = performer
        self.waveform = waveform


@register
class DocumentAttributeFilename(TLObject):
    """
    TL: documentAttributeFilename  (0x15590068)
    Type: DocumentAttribute

    file_name: string
    """
    CONSTRUCTOR_ID = 0x15590068
    QUALNAME = 'documentAttributeFilename'
    _PARAMS = (
        ('file_name', 'file_name', 'string'),
    )

    def __init__(self, file_name: str):
        self.file_name = file_name


@register
class DocumentAttributeHasStickers(TLObject):
    """
    TL: documentAttributeHasStickers  (0x9801d2f7)
    Type: DocumentAttribute
    """
    CONSTRUCTOR_ID = 0x9801d2f7
    QUALNAME = 'documentAttributeHasStickers'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class StickerPack(TLObject):
    """
    TL: stickerPack  (0x12b299d4)
    Type: StickerPack

    emoticon: string
    documents: Vector<long>
    """
    CONSTRUCTOR_ID = 0x12b299d4
    QUALNAME = 'stickerPack'
    _PARAMS = (
        ('emoticon', 'emoticon', 'string'),
        ('documents', 'documents', 'Vector<long>'),
    )

    def __init__(self, emoticon: str, documents: list):
        self.emoticon = emoticon
        self.documents = documents


@register
class WebPageEmpty(TLObject):
    """
    TL: webPageEmpty  (0xeb1477e8)
    Type: WebPage

    id: long
    """
    CONSTRUCTOR_ID = 0xeb1477e8
    QUALNAME = 'webPageEmpty'
    _PARAMS = (
        ('id', 'id', 'long'),
    )

    def __init__(self, id: int):
        self.id = id


@register
class WebPagePending(TLObject):
    """
    TL: webPagePending  (0xc586da1c)
    Type: WebPage

    id: long
    date: int
    """
    CONSTRUCTOR_ID = 0xc586da1c
    QUALNAME = 'webPagePending'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('date', 'date', 'int'),
    )

    def __init__(self, id: int, date: int):
        self.id = id
        self.date = date


@register
class WebPage(TLObject):
    """
    TL: webPage  (0xe89c45b2)
    Type: WebPage

    id: long
    url: string
    display_url: string
    hash: int
    type: flags.0?string
    site_name: flags.1?string
    title: flags.2?string
    description: flags.3?string
    photo: flags.4?Photo
    embed_url: flags.5?string
    embed_type: flags.5?string
    embed_width: flags.6?int
    embed_height: flags.6?int
    duration: flags.7?int
    author: flags.8?string
    document: flags.9?Document
    cached_page: flags.10?Page
    attributes: flags.12?Vector<WebPageAttribute>
    """
    CONSTRUCTOR_ID = 0xe89c45b2
    QUALNAME = 'webPage'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('id', 'id', 'long'),
        ('url', 'url', 'string'),
        ('display_url', 'display_url', 'string'),
        ('hash', 'hash', 'int'),
        ('type', 'type', 'flags.0?string'),
        ('site_name', 'site_name', 'flags.1?string'),
        ('title', 'title', 'flags.2?string'),
        ('description', 'description', 'flags.3?string'),
        ('photo', 'photo', 'flags.4?Photo'),
        ('embed_url', 'embed_url', 'flags.5?string'),
        ('embed_type', 'embed_type', 'flags.5?string'),
        ('embed_width', 'embed_width', 'flags.6?int'),
        ('embed_height', 'embed_height', 'flags.6?int'),
        ('duration', 'duration', 'flags.7?int'),
        ('author', 'author', 'flags.8?string'),
        ('document', 'document', 'flags.9?Document'),
        ('cached_page', 'cached_page', 'flags.10?Page'),
        ('attributes', 'attributes', 'flags.12?Vector<WebPageAttribute>'),
    )

    def __init__(self, id: int, url: str, display_url: str, hash: int, type: str = None, site_name: str = None, title: str = None, description: str = None, photo: 'TLObject' = None, embed_url: str = None, embed_type: str = None, embed_width: int = None, embed_height: int = None, duration: int = None, author: str = None, document: 'TLObject' = None, cached_page: 'TLObject' = None, attributes: list = None):
        self.id = id
        self.url = url
        self.display_url = display_url
        self.hash = hash
        self.type = type
        self.site_name = site_name
        self.title = title
        self.description = description
        self.photo = photo
        self.embed_url = embed_url
        self.embed_type = embed_type
        self.embed_width = embed_width
        self.embed_height = embed_height
        self.duration = duration
        self.author = author
        self.document = document
        self.cached_page = cached_page
        self.attributes = attributes


@register
class WebPageNotModified(TLObject):
    """
    TL: webPageNotModified  (0x7311ca11)
    Type: WebPage

    cached_page_views: flags.0?int
    """
    CONSTRUCTOR_ID = 0x7311ca11
    QUALNAME = 'webPageNotModified'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('cached_page_views', 'cached_page_views', 'flags.0?int'),
    )

    def __init__(self, cached_page_views: int = None):
        self.cached_page_views = cached_page_views


@register
class Authorization(TLObject):
    """
    TL: authorization  (0xad01d61d)
    Type: Authorization

    current: flags.0?true
    official_app: flags.1?true
    password_pending: flags.2?true
    hash: long
    device_model: string
    platform: string
    system_version: string
    api_id: int
    app_name: string
    app_version: string
    date_created: int
    date_active: int
    ip: string
    country: string
    region: string
    """
    CONSTRUCTOR_ID = 0xad01d61d
    QUALNAME = 'authorization'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('current', 'current', 'flags.0?true'),
        ('official_app', 'official_app', 'flags.1?true'),
        ('password_pending', 'password_pending', 'flags.2?true'),
        ('hash', 'hash', 'long'),
        ('device_model', 'device_model', 'string'),
        ('platform', 'platform', 'string'),
        ('system_version', 'system_version', 'string'),
        ('api_id', 'api_id', 'int'),
        ('app_name', 'app_name', 'string'),
        ('app_version', 'app_version', 'string'),
        ('date_created', 'date_created', 'int'),
        ('date_active', 'date_active', 'int'),
        ('ip', 'ip', 'string'),
        ('country', 'country', 'string'),
        ('region', 'region', 'string'),
    )

    def __init__(self, hash: int, device_model: str, platform: str, system_version: str, api_id: int, app_name: str, app_version: str, date_created: int, date_active: int, ip: str, country: str, region: str, current: bool = None, official_app: bool = None, password_pending: bool = None):
        self.current = current
        self.official_app = official_app
        self.password_pending = password_pending
        self.hash = hash
        self.device_model = device_model
        self.platform = platform
        self.system_version = system_version
        self.api_id = api_id
        self.app_name = app_name
        self.app_version = app_version
        self.date_created = date_created
        self.date_active = date_active
        self.ip = ip
        self.country = country
        self.region = region


@register
class ReceivedNotifyMessage(TLObject):
    """
    TL: receivedNotifyMessage  (0xa384b779)
    Type: ReceivedNotifyMessage

    id: int
    flags: int
    """
    CONSTRUCTOR_ID = 0xa384b779
    QUALNAME = 'receivedNotifyMessage'
    _PARAMS = (
        ('id', 'id', 'int'),
        ('flags', 'flags', 'int'),
    )

    def __init__(self, id: int, flags: int):
        self.id = id
        self.flags = flags


@register
class ChatInviteExported(TLObject):
    """
    TL: chatInviteExported  (0xb18105e8)
    Type: ExportedChatInvite

    revoked: flags.0?true
    permanent: flags.5?true
    link: string
    admin_id: long
    date: int
    start_date: flags.4?int
    expire_date: flags.1?int
    usage_limit: flags.2?int
    usage: flags.3?int
    """
    CONSTRUCTOR_ID = 0xb18105e8
    QUALNAME = 'chatInviteExported'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('revoked', 'revoked', 'flags.0?true'),
        ('permanent', 'permanent', 'flags.5?true'),
        ('link', 'link', 'string'),
        ('admin_id', 'admin_id', 'long'),
        ('date', 'date', 'int'),
        ('start_date', 'start_date', 'flags.4?int'),
        ('expire_date', 'expire_date', 'flags.1?int'),
        ('usage_limit', 'usage_limit', 'flags.2?int'),
        ('usage', 'usage', 'flags.3?int'),
    )

    def __init__(self, link: str, admin_id: int, date: int, revoked: bool = None, permanent: bool = None, start_date: int = None, expire_date: int = None, usage_limit: int = None, usage: int = None):
        self.revoked = revoked
        self.permanent = permanent
        self.link = link
        self.admin_id = admin_id
        self.date = date
        self.start_date = start_date
        self.expire_date = expire_date
        self.usage_limit = usage_limit
        self.usage = usage


@register
class ChatInviteExportedLayer122(TLObject):
    """
    TL: chatInviteExportedLayer122  (0xfc2e05bc)
    Type: ExportedChatInvite

    link: string
    """
    CONSTRUCTOR_ID = 0xfc2e05bc
    QUALNAME = 'chatInviteExportedLayer122'
    _PARAMS = (
        ('link', 'link', 'string'),
    )

    def __init__(self, link: str):
        self.link = link


@register
class ChatInviteEmptyLayer122(TLObject):
    """
    TL: chatInviteEmptyLayer122  (0x69df3769)
    Type: ExportedChatInvite
    """
    CONSTRUCTOR_ID = 0x69df3769
    QUALNAME = 'chatInviteEmptyLayer122'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class ChatInviteAlready(TLObject):
    """
    TL: chatInviteAlready  (0x5a686d7c)
    Type: ChatInvite

    chat: Chat
    """
    CONSTRUCTOR_ID = 0x5a686d7c
    QUALNAME = 'chatInviteAlready'
    _PARAMS = (
        ('chat', 'chat', 'Chat'),
    )

    def __init__(self, chat: 'TLObject'):
        self.chat = chat


@register
class ChatInvite(TLObject):
    """
    TL: chatInvite  (0xdfc2f58e)
    Type: ChatInvite

    channel: flags.0?true
    broadcast: flags.1?true
    public: flags.2?true
    megagroup: flags.3?true
    title: string
    photo: Photo
    participants_count: int
    participants: flags.4?Vector<User>
    """
    CONSTRUCTOR_ID = 0xdfc2f58e
    QUALNAME = 'chatInvite'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('channel', 'channel', 'flags.0?true'),
        ('broadcast', 'broadcast', 'flags.1?true'),
        ('public', 'public', 'flags.2?true'),
        ('megagroup', 'megagroup', 'flags.3?true'),
        ('title', 'title', 'string'),
        ('photo', 'photo', 'Photo'),
        ('participants_count', 'participants_count', 'int'),
        ('participants', 'participants', 'flags.4?Vector<User>'),
    )

    def __init__(self, title: str, photo: 'TLObject', participants_count: int, channel: bool = None, broadcast: bool = None, public: bool = None, megagroup: bool = None, participants: list = None):
        self.channel = channel
        self.broadcast = broadcast
        self.public = public
        self.megagroup = megagroup
        self.title = title
        self.photo = photo
        self.participants_count = participants_count
        self.participants = participants


@register
class ChatInviteLayer84(TLObject):
    """
    TL: chatInviteLayer84  (0xdb74f558)
    Type: ChatInvite

    channel: flags.0?true
    broadcast: flags.1?true
    public: flags.2?true
    megagroup: flags.3?true
    title: string
    photo: ChatPhoto
    participants_count: int
    participants: flags.4?Vector<User>
    """
    CONSTRUCTOR_ID = 0xdb74f558
    QUALNAME = 'chatInviteLayer84'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('channel', 'channel', 'flags.0?true'),
        ('broadcast', 'broadcast', 'flags.1?true'),
        ('public', 'public', 'flags.2?true'),
        ('megagroup', 'megagroup', 'flags.3?true'),
        ('title', 'title', 'string'),
        ('photo', 'photo', 'ChatPhoto'),
        ('participants_count', 'participants_count', 'int'),
        ('participants', 'participants', 'flags.4?Vector<User>'),
    )

    def __init__(self, title: str, photo: 'TLObject', participants_count: int, channel: bool = None, broadcast: bool = None, public: bool = None, megagroup: bool = None, participants: list = None):
        self.channel = channel
        self.broadcast = broadcast
        self.public = public
        self.megagroup = megagroup
        self.title = title
        self.photo = photo
        self.participants_count = participants_count
        self.participants = participants


@register
class ChatInvitePeek(TLObject):
    """
    TL: chatInvitePeek  (0x61695cb0)
    Type: ChatInvite

    chat: Chat
    expires: int
    """
    CONSTRUCTOR_ID = 0x61695cb0
    QUALNAME = 'chatInvitePeek'
    _PARAMS = (
        ('chat', 'chat', 'Chat'),
        ('expires', 'expires', 'int'),
    )

    def __init__(self, chat: 'TLObject', expires: int):
        self.chat = chat
        self.expires = expires


@register
class InputStickerSetEmpty(TLObject):
    """
    TL: inputStickerSetEmpty  (0xffb62b95)
    Type: InputStickerSet
    """
    CONSTRUCTOR_ID = 0xffb62b95
    QUALNAME = 'inputStickerSetEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputStickerSetID(TLObject):
    """
    TL: inputStickerSetID  (0x9de7a269)
    Type: InputStickerSet

    id: long
    access_hash: long
    """
    CONSTRUCTOR_ID = 0x9de7a269
    QUALNAME = 'inputStickerSetID'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
    )

    def __init__(self, id: int, access_hash: int):
        self.id = id
        self.access_hash = access_hash


@register
class InputStickerSetShortName(TLObject):
    """
    TL: inputStickerSetShortName  (0x861cc8a0)
    Type: InputStickerSet

    short_name: string
    """
    CONSTRUCTOR_ID = 0x861cc8a0
    QUALNAME = 'inputStickerSetShortName'
    _PARAMS = (
        ('short_name', 'short_name', 'string'),
    )

    def __init__(self, short_name: str):
        self.short_name = short_name


@register
class InputStickerSetAnimatedEmoji(TLObject):
    """
    TL: inputStickerSetAnimatedEmoji  (0x028703c8)
    Type: InputStickerSet
    """
    CONSTRUCTOR_ID = 0x028703c8
    QUALNAME = 'inputStickerSetAnimatedEmoji'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputStickerSetPremiumGifts(TLObject):
    """
    TL: inputStickerSetPremiumGifts  (0xc88b3b02)
    Type: InputStickerSet
    """
    CONSTRUCTOR_ID = 0xc88b3b02
    QUALNAME = 'inputStickerSetPremiumGifts'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputStickerSetEmojiGenericAnimations(TLObject):
    """
    TL: inputStickerSetEmojiGenericAnimations  (0x04c4d4ce)
    Type: InputStickerSet
    """
    CONSTRUCTOR_ID = 0x04c4d4ce
    QUALNAME = 'inputStickerSetEmojiGenericAnimations'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputStickerSetEmojiDefaultStatuses(TLObject):
    """
    TL: inputStickerSetEmojiDefaultStatuses  (0x29d0f5ee)
    Type: InputStickerSet
    """
    CONSTRUCTOR_ID = 0x29d0f5ee
    QUALNAME = 'inputStickerSetEmojiDefaultStatuses'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputStickerSetEmojiDefaultTopicIcons(TLObject):
    """
    TL: inputStickerSetEmojiDefaultTopicIcons  (0x44c1f8e9)
    Type: InputStickerSet
    """
    CONSTRUCTOR_ID = 0x44c1f8e9
    QUALNAME = 'inputStickerSetEmojiDefaultTopicIcons'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputStickerSetTonGifts(TLObject):
    """
    TL: inputStickerSetTonGifts  (0x1cf671a0)
    Type: InputStickerSet
    """
    CONSTRUCTOR_ID = 0x1cf671a0
    QUALNAME = 'inputStickerSetTonGifts'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputStickerSetDice(TLObject):
    """
    TL: inputStickerSetDice  (0xe67f520e)
    Type: InputStickerSet

    emoticon: string
    """
    CONSTRUCTOR_ID = 0xe67f520e
    QUALNAME = 'inputStickerSetDice'
    _PARAMS = (
        ('emoticon', 'emoticon', 'string'),
    )

    def __init__(self, emoticon: str):
        self.emoticon = emoticon


@register
class StickerSet(TLObject):
    """
    TL: stickerSet  (0xd7df217a)
    Type: StickerSet

    archived: flags.1?true
    official: flags.2?true
    masks: flags.3?true
    animated: flags.5?true
    installed_date: flags.0?int
    id: long
    access_hash: long
    title: string
    short_name: string
    thumbs: flags.4?Vector<PhotoSize>
    thumb_dc_id: flags.4?int
    thumb_version: flags.4?int
    count: int
    hash: int
    """
    CONSTRUCTOR_ID = 0xd7df217a
    QUALNAME = 'stickerSet'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('archived', 'archived', 'flags.1?true'),
        ('official', 'official', 'flags.2?true'),
        ('masks', 'masks', 'flags.3?true'),
        ('animated', 'animated', 'flags.5?true'),
        ('installed_date', 'installed_date', 'flags.0?int'),
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('title', 'title', 'string'),
        ('short_name', 'short_name', 'string'),
        ('thumbs', 'thumbs', 'flags.4?Vector<PhotoSize>'),
        ('thumb_dc_id', 'thumb_dc_id', 'flags.4?int'),
        ('thumb_version', 'thumb_version', 'flags.4?int'),
        ('count', 'count', 'int'),
        ('hash', 'hash', 'int'),
    )

    def __init__(self, id: int, access_hash: int, title: str, short_name: str, count: int, hash: int, archived: bool = None, official: bool = None, masks: bool = None, animated: bool = None, installed_date: int = None, thumbs: list = None, thumb_dc_id: int = None, thumb_version: int = None):
        self.archived = archived
        self.official = official
        self.masks = masks
        self.animated = animated
        self.installed_date = installed_date
        self.id = id
        self.access_hash = access_hash
        self.title = title
        self.short_name = short_name
        self.thumbs = thumbs
        self.thumb_dc_id = thumb_dc_id
        self.thumb_version = thumb_version
        self.count = count
        self.hash = hash


@register
class StickerKeyword(TLObject):
    """
    TL: stickerKeyword  (0xfcfeb29c)
    Type: StickerKeyword

    document_id: long
    keyword: Vector<string>
    """
    CONSTRUCTOR_ID = 0xfcfeb29c
    QUALNAME = 'stickerKeyword'
    _PARAMS = (
        ('document_id', 'document_id', 'long'),
        ('keyword', 'keyword', 'Vector<string>'),
    )

    def __init__(self, document_id: int, keyword: list):
        self.document_id = document_id
        self.keyword = keyword


@register
class AltStickerSet(TLObject):
    """
    TL: stickerSet  (0x2dd14edc)
    Type: StickerSet

    archived: flags.1?true
    official: flags.2?true
    masks: flags.3?true
    emojis: flags.7?true
    text_color: flags.9?true
    channel_emoji_status: flags.10?true
    creator: flags.11?true
    installed_date: flags.0?int
    id: long
    access_hash: long
    title: string
    short_name: string
    thumbs: flags.4?Vector<PhotoSize>
    thumb_dc_id: flags.4?int
    thumb_version: flags.4?int
    thumb_document_id: flags.8?long
    count: int
    hash: int
    """
    CONSTRUCTOR_ID = 0x2dd14edc
    QUALNAME = 'stickerSet'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('archived', 'archived', 'flags.1?true'),
        ('official', 'official', 'flags.2?true'),
        ('masks', 'masks', 'flags.3?true'),
        ('emojis', 'emojis', 'flags.7?true'),
        ('text_color', 'text_color', 'flags.9?true'),
        ('channel_emoji_status', 'channel_emoji_status', 'flags.10?true'),
        ('creator', 'creator', 'flags.11?true'),
        ('installed_date', 'installed_date', 'flags.0?int'),
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('title', 'title', 'string'),
        ('short_name', 'short_name', 'string'),
        ('thumbs', 'thumbs', 'flags.4?Vector<PhotoSize>'),
        ('thumb_dc_id', 'thumb_dc_id', 'flags.4?int'),
        ('thumb_version', 'thumb_version', 'flags.4?int'),
        ('thumb_document_id', 'thumb_document_id', 'flags.8?long'),
        ('count', 'count', 'int'),
        ('hash', 'hash', 'int'),
    )

    def __init__(self, id: int, access_hash: int, title: str, short_name: str, count: int, hash: int, archived: bool = None, official: bool = None, masks: bool = None, emojis: bool = None, text_color: bool = None, channel_emoji_status: bool = None, creator: bool = None, installed_date: int = None, thumbs: list = None, thumb_dc_id: int = None, thumb_version: int = None, thumb_document_id: int = None):
        self.archived = archived
        self.official = official
        self.masks = masks
        self.emojis = emojis
        self.text_color = text_color
        self.channel_emoji_status = channel_emoji_status
        self.creator = creator
        self.installed_date = installed_date
        self.id = id
        self.access_hash = access_hash
        self.title = title
        self.short_name = short_name
        self.thumbs = thumbs
        self.thumb_dc_id = thumb_dc_id
        self.thumb_version = thumb_version
        self.thumb_document_id = thumb_document_id
        self.count = count
        self.hash = hash


@register
class BotCommand(TLObject):
    """
    TL: botCommand  (0xc27ac8c7)
    Type: BotCommand

    command: string
    description: string
    """
    CONSTRUCTOR_ID = 0xc27ac8c7
    QUALNAME = 'botCommand'
    _PARAMS = (
        ('command', 'command', 'string'),
        ('description', 'description', 'string'),
    )

    def __init__(self, command: str, description: str):
        self.command = command
        self.description = description


@register
class BotInfo(TLObject):
    """
    TL: botInfo  (0x8f300b57)
    Type: BotInfo

    user_id: flags.0?long
    description: flags.1?string
    description_photo: flags.4?Photo
    description_document: flags.5?Document
    commands: flags.2?Vector<BotCommand>
    menu_button: flags.3?BotMenuButton
    """
    CONSTRUCTOR_ID = 0x8f300b57
    QUALNAME = 'botInfo'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('user_id', 'user_id', 'flags.0?long'),
        ('description', 'description', 'flags.1?string'),
        ('description_photo', 'description_photo', 'flags.4?Photo'),
        ('description_document', 'description_document', 'flags.5?Document'),
        ('commands', 'commands', 'flags.2?Vector<BotCommand>'),
        ('menu_button', 'menu_button', 'flags.3?BotMenuButton'),
    )

    def __init__(self, user_id: int = None, description: str = None, description_photo: 'TLObject' = None, description_document: 'TLObject' = None, commands: list = None, menu_button: 'TLObject' = None):
        self.user_id = user_id
        self.description = description
        self.description_photo = description_photo
        self.description_document = description_document
        self.commands = commands
        self.menu_button = menu_button


@register
class BotMenuButtonDefault(TLObject):
    """
    TL: botMenuButtonDefault  (0x7533a588)
    Type: BotMenuButton
    """
    CONSTRUCTOR_ID = 0x7533a588
    QUALNAME = 'botMenuButtonDefault'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class BotMenuButtonCommands(TLObject):
    """
    TL: botMenuButtonCommands  (0x4258c205)
    Type: BotMenuButton
    """
    CONSTRUCTOR_ID = 0x4258c205
    QUALNAME = 'botMenuButtonCommands'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class BotMenuButton(TLObject):
    """
    TL: botMenuButton  (0xc7b57ce6)
    Type: BotMenuButton

    text: string
    url: string
    """
    CONSTRUCTOR_ID = 0xc7b57ce6
    QUALNAME = 'botMenuButton'
    _PARAMS = (
        ('text', 'text', 'string'),
        ('url', 'url', 'string'),
    )

    def __init__(self, text: str, url: str):
        self.text = text
        self.url = url


@register
class WebViewResultUrl(TLObject):
    """
    TL: webViewResultUrl  (0x0c14557c)
    Type: WebViewResult

    query_id: long
    url: string
    """
    CONSTRUCTOR_ID = 0x0c14557c
    QUALNAME = 'webViewResultUrl'
    _PARAMS = (
        ('query_id', 'query_id', 'long'),
        ('url', 'url', 'string'),
    )

    def __init__(self, query_id: int, url: str):
        self.query_id = query_id
        self.url = url


@register
class AppWebViewResultUrl(TLObject):
    """
    TL: appWebViewResultUrl  (0x3c1b4f0d)
    Type: AppWebViewResult

    url: string
    """
    CONSTRUCTOR_ID = 0x3c1b4f0d
    QUALNAME = 'appWebViewResultUrl'
    _PARAMS = (
        ('url', 'url', 'string'),
    )

    def __init__(self, url: str):
        self.url = url


@register
class WebViewMessageSent(TLObject):
    """
    TL: webViewMessageSent  (0x0c94511c)
    Type: WebViewMessageSent

    msg_id: flags.0?InputBotInlineMessageID
    """
    CONSTRUCTOR_ID = 0x0c94511c
    QUALNAME = 'webViewMessageSent'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('msg_id', 'msg_id', 'flags.0?InputBotInlineMessageID'),
    )

    def __init__(self, msg_id: 'TLObject' = None):
        self.msg_id = msg_id


@register
class KeyboardButton(TLObject):
    """
    TL: keyboardButton  (0xa2fa4880)
    Type: KeyboardButton

    text: string
    """
    CONSTRUCTOR_ID = 0xa2fa4880
    QUALNAME = 'keyboardButton'
    _PARAMS = (
        ('text', 'text', 'string'),
    )

    def __init__(self, text: str):
        self.text = text


@register
class KeyboardButtonUrl(TLObject):
    """
    TL: keyboardButtonUrl  (0x258aff05)
    Type: KeyboardButton

    text: string
    url: string
    """
    CONSTRUCTOR_ID = 0x258aff05
    QUALNAME = 'keyboardButtonUrl'
    _PARAMS = (
        ('text', 'text', 'string'),
        ('url', 'url', 'string'),
    )

    def __init__(self, text: str, url: str):
        self.text = text
        self.url = url


@register
class KeyboardButtonCallback(TLObject):
    """
    TL: keyboardButtonCallback  (0x35bbdb6b)
    Type: KeyboardButton

    requires_password: flags.0?true
    text: string
    data: bytes
    """
    CONSTRUCTOR_ID = 0x35bbdb6b
    QUALNAME = 'keyboardButtonCallback'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('requires_password', 'requires_password', 'flags.0?true'),
        ('text', 'text', 'string'),
        ('data', 'data', 'bytes'),
    )

    def __init__(self, text: str, data: bytes, requires_password: bool = None):
        self.requires_password = requires_password
        self.text = text
        self.data = data


@register
class KeyboardButtonRequestPhone(TLObject):
    """
    TL: keyboardButtonRequestPhone  (0xb16a6c29)
    Type: KeyboardButton

    text: string
    """
    CONSTRUCTOR_ID = 0xb16a6c29
    QUALNAME = 'keyboardButtonRequestPhone'
    _PARAMS = (
        ('text', 'text', 'string'),
    )

    def __init__(self, text: str):
        self.text = text


@register
class KeyboardButtonRequestGeoLocation(TLObject):
    """
    TL: keyboardButtonRequestGeoLocation  (0xfc796b3f)
    Type: KeyboardButton

    text: string
    """
    CONSTRUCTOR_ID = 0xfc796b3f
    QUALNAME = 'keyboardButtonRequestGeoLocation'
    _PARAMS = (
        ('text', 'text', 'string'),
    )

    def __init__(self, text: str):
        self.text = text


@register
class KeyboardButtonSwitchInline(TLObject):
    """
    TL: keyboardButtonSwitchInline  (0x0568a748)
    Type: KeyboardButton

    same_peer: flags.0?true
    text: string
    query: string
    """
    CONSTRUCTOR_ID = 0x0568a748
    QUALNAME = 'keyboardButtonSwitchInline'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('same_peer', 'same_peer', 'flags.0?true'),
        ('text', 'text', 'string'),
        ('query', 'query', 'string'),
    )

    def __init__(self, text: str, query: str, same_peer: bool = None):
        self.same_peer = same_peer
        self.text = text
        self.query = query


@register
class KeyboardButtonGame(TLObject):
    """
    TL: keyboardButtonGame  (0x50f41ccf)
    Type: KeyboardButton

    text: string
    """
    CONSTRUCTOR_ID = 0x50f41ccf
    QUALNAME = 'keyboardButtonGame'
    _PARAMS = (
        ('text', 'text', 'string'),
    )

    def __init__(self, text: str):
        self.text = text


@register
class KeyboardButtonBuy(TLObject):
    """
    TL: keyboardButtonBuy  (0xafd93fbb)
    Type: KeyboardButton

    text: string
    """
    CONSTRUCTOR_ID = 0xafd93fbb
    QUALNAME = 'keyboardButtonBuy'
    _PARAMS = (
        ('text', 'text', 'string'),
    )

    def __init__(self, text: str):
        self.text = text


@register
class KeyboardButtonUrlAuth(TLObject):
    """
    TL: keyboardButtonUrlAuth  (0x10b78d29)
    Type: KeyboardButton

    text: string
    fwd_text: flags.0?string
    url: string
    button_id: int
    """
    CONSTRUCTOR_ID = 0x10b78d29
    QUALNAME = 'keyboardButtonUrlAuth'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('text', 'text', 'string'),
        ('fwd_text', 'fwd_text', 'flags.0?string'),
        ('url', 'url', 'string'),
        ('button_id', 'button_id', 'int'),
    )

    def __init__(self, text: str, url: str, button_id: int, fwd_text: str = None):
        self.text = text
        self.fwd_text = fwd_text
        self.url = url
        self.button_id = button_id


@register
class InputKeyboardButtonUrlAuth(TLObject):
    """
    TL: inputKeyboardButtonUrlAuth  (0xd02e7fd4)
    Type: KeyboardButton

    request_write_access: flags.0?true
    text: string
    fwd_text: flags.1?string
    url: string
    bot: InputUser
    """
    CONSTRUCTOR_ID = 0xd02e7fd4
    QUALNAME = 'inputKeyboardButtonUrlAuth'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('request_write_access', 'request_write_access', 'flags.0?true'),
        ('text', 'text', 'string'),
        ('fwd_text', 'fwd_text', 'flags.1?string'),
        ('url', 'url', 'string'),
        ('bot', 'bot', 'InputUser'),
    )

    def __init__(self, text: str, url: str, bot: 'TLObject', request_write_access: bool = None, fwd_text: str = None):
        self.request_write_access = request_write_access
        self.text = text
        self.fwd_text = fwd_text
        self.url = url
        self.bot = bot


@register
class KeyboardButtonRequestPoll(TLObject):
    """
    TL: keyboardButtonRequestPoll  (0xbbc7515d)
    Type: KeyboardButton

    quiz: flags.0?Bool
    text: string
    """
    CONSTRUCTOR_ID = 0xbbc7515d
    QUALNAME = 'keyboardButtonRequestPoll'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('quiz', 'quiz', 'flags.0?Bool'),
        ('text', 'text', 'string'),
    )

    def __init__(self, text: str, quiz: bool = None):
        self.quiz = quiz
        self.text = text


@register
class KeyboardButtonRow(TLObject):
    """
    TL: keyboardButtonRow  (0x77608b83)
    Type: KeyboardButtonRow

    buttons: Vector<KeyboardButton>
    """
    CONSTRUCTOR_ID = 0x77608b83
    QUALNAME = 'keyboardButtonRow'
    _PARAMS = (
        ('buttons', 'buttons', 'Vector<KeyboardButton>'),
    )

    def __init__(self, buttons: list):
        self.buttons = buttons


@register
class ReplyKeyboardHide(TLObject):
    """
    TL: replyKeyboardHide  (0xa03e5b85)
    Type: ReplyMarkup

    selective: flags.2?true
    """
    CONSTRUCTOR_ID = 0xa03e5b85
    QUALNAME = 'replyKeyboardHide'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('selective', 'selective', 'flags.2?true'),
    )

    def __init__(self, selective: bool = None):
        self.selective = selective


@register
class ReplyKeyboardForceReply(TLObject):
    """
    TL: replyKeyboardForceReply  (0x86b40b08)
    Type: ReplyMarkup

    single_use: flags.1?true
    selective: flags.2?true
    placeholder: flags.3?string
    """
    CONSTRUCTOR_ID = 0x86b40b08
    QUALNAME = 'replyKeyboardForceReply'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('single_use', 'single_use', 'flags.1?true'),
        ('selective', 'selective', 'flags.2?true'),
        ('placeholder', 'placeholder', 'flags.3?string'),
    )

    def __init__(self, single_use: bool = None, selective: bool = None, placeholder: str = None):
        self.single_use = single_use
        self.selective = selective
        self.placeholder = placeholder


@register
class ReplyKeyboardMarkup(TLObject):
    """
    TL: replyKeyboardMarkup  (0x85dd99d1)
    Type: ReplyMarkup

    resize: flags.0?true
    single_use: flags.1?true
    selective: flags.2?true
    rows: Vector<KeyboardButtonRow>
    placeholder: flags.3?string
    """
    CONSTRUCTOR_ID = 0x85dd99d1
    QUALNAME = 'replyKeyboardMarkup'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('resize', 'resize', 'flags.0?true'),
        ('single_use', 'single_use', 'flags.1?true'),
        ('selective', 'selective', 'flags.2?true'),
        ('rows', 'rows', 'Vector<KeyboardButtonRow>'),
        ('placeholder', 'placeholder', 'flags.3?string'),
    )

    def __init__(self, rows: list, resize: bool = None, single_use: bool = None, selective: bool = None, placeholder: str = None):
        self.resize = resize
        self.single_use = single_use
        self.selective = selective
        self.rows = rows
        self.placeholder = placeholder


@register
class ReplyInlineMarkup(TLObject):
    """
    TL: replyInlineMarkup  (0x48a30254)
    Type: ReplyMarkup

    rows: Vector<KeyboardButtonRow>
    """
    CONSTRUCTOR_ID = 0x48a30254
    QUALNAME = 'replyInlineMarkup'
    _PARAMS = (
        ('rows', 'rows', 'Vector<KeyboardButtonRow>'),
    )

    def __init__(self, rows: list):
        self.rows = rows


@register
class MessageEntityUnknown(TLObject):
    """
    TL: messageEntityUnknown  (0xbb92ba95)
    Type: MessageEntity

    offset: int
    length: int
    """
    CONSTRUCTOR_ID = 0xbb92ba95
    QUALNAME = 'messageEntityUnknown'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('length', 'length', 'int'),
    )

    def __init__(self, offset: int, length: int):
        self.offset = offset
        self.length = length


@register
class MessageEntityMention(TLObject):
    """
    TL: messageEntityMention  (0xfa04579d)
    Type: MessageEntity

    offset: int
    length: int
    """
    CONSTRUCTOR_ID = 0xfa04579d
    QUALNAME = 'messageEntityMention'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('length', 'length', 'int'),
    )

    def __init__(self, offset: int, length: int):
        self.offset = offset
        self.length = length


@register
class MessageEntityHashtag(TLObject):
    """
    TL: messageEntityHashtag  (0x6f635b0d)
    Type: MessageEntity

    offset: int
    length: int
    """
    CONSTRUCTOR_ID = 0x6f635b0d
    QUALNAME = 'messageEntityHashtag'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('length', 'length', 'int'),
    )

    def __init__(self, offset: int, length: int):
        self.offset = offset
        self.length = length


@register
class MessageEntityBotCommand(TLObject):
    """
    TL: messageEntityBotCommand  (0x6cef8ac7)
    Type: MessageEntity

    offset: int
    length: int
    """
    CONSTRUCTOR_ID = 0x6cef8ac7
    QUALNAME = 'messageEntityBotCommand'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('length', 'length', 'int'),
    )

    def __init__(self, offset: int, length: int):
        self.offset = offset
        self.length = length


@register
class MessageEntityUrl(TLObject):
    """
    TL: messageEntityUrl  (0x6ed02538)
    Type: MessageEntity

    offset: int
    length: int
    """
    CONSTRUCTOR_ID = 0x6ed02538
    QUALNAME = 'messageEntityUrl'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('length', 'length', 'int'),
    )

    def __init__(self, offset: int, length: int):
        self.offset = offset
        self.length = length


@register
class MessageEntityEmail(TLObject):
    """
    TL: messageEntityEmail  (0x64e475c2)
    Type: MessageEntity

    offset: int
    length: int
    """
    CONSTRUCTOR_ID = 0x64e475c2
    QUALNAME = 'messageEntityEmail'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('length', 'length', 'int'),
    )

    def __init__(self, offset: int, length: int):
        self.offset = offset
        self.length = length


@register
class MessageEntityBold(TLObject):
    """
    TL: messageEntityBold  (0xbd610bc9)
    Type: MessageEntity

    offset: int
    length: int
    """
    CONSTRUCTOR_ID = 0xbd610bc9
    QUALNAME = 'messageEntityBold'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('length', 'length', 'int'),
    )

    def __init__(self, offset: int, length: int):
        self.offset = offset
        self.length = length


@register
class MessageEntityItalic(TLObject):
    """
    TL: messageEntityItalic  (0x826f8b60)
    Type: MessageEntity

    offset: int
    length: int
    """
    CONSTRUCTOR_ID = 0x826f8b60
    QUALNAME = 'messageEntityItalic'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('length', 'length', 'int'),
    )

    def __init__(self, offset: int, length: int):
        self.offset = offset
        self.length = length


@register
class MessageEntityCode(TLObject):
    """
    TL: messageEntityCode  (0x28a20571)
    Type: MessageEntity

    offset: int
    length: int
    """
    CONSTRUCTOR_ID = 0x28a20571
    QUALNAME = 'messageEntityCode'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('length', 'length', 'int'),
    )

    def __init__(self, offset: int, length: int):
        self.offset = offset
        self.length = length


@register
class MessageEntityPre(TLObject):
    """
    TL: messageEntityPre  (0x73924be0)
    Type: MessageEntity

    offset: int
    length: int
    language: string
    """
    CONSTRUCTOR_ID = 0x73924be0
    QUALNAME = 'messageEntityPre'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('length', 'length', 'int'),
        ('language', 'language', 'string'),
    )

    def __init__(self, offset: int, length: int, language: str):
        self.offset = offset
        self.length = length
        self.language = language


@register
class MessageEntityTextUrl(TLObject):
    """
    TL: messageEntityTextUrl  (0x76a6d327)
    Type: MessageEntity

    offset: int
    length: int
    url: string
    """
    CONSTRUCTOR_ID = 0x76a6d327
    QUALNAME = 'messageEntityTextUrl'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('length', 'length', 'int'),
        ('url', 'url', 'string'),
    )

    def __init__(self, offset: int, length: int, url: str):
        self.offset = offset
        self.length = length
        self.url = url


@register
class MessageEntityMentionName(TLObject):
    """
    TL: messageEntityMentionName  (0xdc7b1140)
    Type: MessageEntity

    offset: int
    length: int
    user_id: long
    """
    CONSTRUCTOR_ID = 0xdc7b1140
    QUALNAME = 'messageEntityMentionName'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('length', 'length', 'int'),
        ('user_id', 'user_id', 'long'),
    )

    def __init__(self, offset: int, length: int, user_id: int):
        self.offset = offset
        self.length = length
        self.user_id = user_id


@register
class InputMessageEntityMentionName(TLObject):
    """
    TL: inputMessageEntityMentionName  (0x208e68c9)
    Type: MessageEntity

    offset: int
    length: int
    user_id: InputUser
    """
    CONSTRUCTOR_ID = 0x208e68c9
    QUALNAME = 'inputMessageEntityMentionName'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('length', 'length', 'int'),
        ('user_id', 'user_id', 'InputUser'),
    )

    def __init__(self, offset: int, length: int, user_id: 'TLObject'):
        self.offset = offset
        self.length = length
        self.user_id = user_id


@register
class MessageEntityPhone(TLObject):
    """
    TL: messageEntityPhone  (0x9b69e34b)
    Type: MessageEntity

    offset: int
    length: int
    """
    CONSTRUCTOR_ID = 0x9b69e34b
    QUALNAME = 'messageEntityPhone'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('length', 'length', 'int'),
    )

    def __init__(self, offset: int, length: int):
        self.offset = offset
        self.length = length


@register
class MessageEntityCashtag(TLObject):
    """
    TL: messageEntityCashtag  (0x4c4e743f)
    Type: MessageEntity

    offset: int
    length: int
    """
    CONSTRUCTOR_ID = 0x4c4e743f
    QUALNAME = 'messageEntityCashtag'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('length', 'length', 'int'),
    )

    def __init__(self, offset: int, length: int):
        self.offset = offset
        self.length = length


@register
class MessageEntityUnderline(TLObject):
    """
    TL: messageEntityUnderline  (0x9c4e7e8b)
    Type: MessageEntity

    offset: int
    length: int
    """
    CONSTRUCTOR_ID = 0x9c4e7e8b
    QUALNAME = 'messageEntityUnderline'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('length', 'length', 'int'),
    )

    def __init__(self, offset: int, length: int):
        self.offset = offset
        self.length = length


@register
class MessageEntityStrike(TLObject):
    """
    TL: messageEntityStrike  (0xbf0693d4)
    Type: MessageEntity

    offset: int
    length: int
    """
    CONSTRUCTOR_ID = 0xbf0693d4
    QUALNAME = 'messageEntityStrike'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('length', 'length', 'int'),
    )

    def __init__(self, offset: int, length: int):
        self.offset = offset
        self.length = length


@register
class MessageEntityBlockquote(TLObject):
    """
    TL: messageEntityBlockquote  (0x020df5d0)
    Type: MessageEntity

    offset: int
    length: int
    """
    CONSTRUCTOR_ID = 0x020df5d0
    QUALNAME = 'messageEntityBlockquote'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('length', 'length', 'int'),
    )

    def __init__(self, offset: int, length: int):
        self.offset = offset
        self.length = length


@register
class MessageEntityBankCard(TLObject):
    """
    TL: messageEntityBankCard  (0x761e6af4)
    Type: MessageEntity

    offset: int
    length: int
    """
    CONSTRUCTOR_ID = 0x761e6af4
    QUALNAME = 'messageEntityBankCard'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('length', 'length', 'int'),
    )

    def __init__(self, offset: int, length: int):
        self.offset = offset
        self.length = length


@register
class InputChannelEmpty(TLObject):
    """
    TL: inputChannelEmpty  (0xee8c1e86)
    Type: InputChannel
    """
    CONSTRUCTOR_ID = 0xee8c1e86
    QUALNAME = 'inputChannelEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputChannel(TLObject):
    """
    TL: inputChannel  (0xf35aec28)
    Type: InputChannel

    channel_id: long
    access_hash: long
    """
    CONSTRUCTOR_ID = 0xf35aec28
    QUALNAME = 'inputChannel'
    _PARAMS = (
        ('channel_id', 'channel_id', 'long'),
        ('access_hash', 'access_hash', 'long'),
    )

    def __init__(self, channel_id: int, access_hash: int):
        self.channel_id = channel_id
        self.access_hash = access_hash


@register
class InputChannelFromMessage(TLObject):
    """
    TL: inputChannelFromMessage  (0x5b934f9d)
    Type: InputChannel

    peer: InputPeer
    msg_id: int
    channel_id: long
    """
    CONSTRUCTOR_ID = 0x5b934f9d
    QUALNAME = 'inputChannelFromMessage'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('msg_id', 'msg_id', 'int'),
        ('channel_id', 'channel_id', 'long'),
    )

    def __init__(self, peer: 'TLObject', msg_id: int, channel_id: int):
        self.peer = peer
        self.msg_id = msg_id
        self.channel_id = channel_id


@register
class MessageRange(TLObject):
    """
    TL: messageRange  (0x0ae30253)
    Type: MessageRange

    min_id: int
    max_id: int
    """
    CONSTRUCTOR_ID = 0x0ae30253
    QUALNAME = 'messageRange'
    _PARAMS = (
        ('min_id', 'min_id', 'int'),
        ('max_id', 'max_id', 'int'),
    )

    def __init__(self, min_id: int, max_id: int):
        self.min_id = min_id
        self.max_id = max_id


@register
class ChannelMessagesFilterEmpty(TLObject):
    """
    TL: channelMessagesFilterEmpty  (0x94d42ee7)
    Type: ChannelMessagesFilter
    """
    CONSTRUCTOR_ID = 0x94d42ee7
    QUALNAME = 'channelMessagesFilterEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class ChannelMessagesFilter(TLObject):
    """
    TL: channelMessagesFilter  (0xcd77d957)
    Type: ChannelMessagesFilter

    exclude_new_messages: flags.1?true
    ranges: Vector<MessageRange>
    """
    CONSTRUCTOR_ID = 0xcd77d957
    QUALNAME = 'channelMessagesFilter'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('exclude_new_messages', 'exclude_new_messages', 'flags.1?true'),
        ('ranges', 'ranges', 'Vector<MessageRange>'),
    )

    def __init__(self, ranges: list, exclude_new_messages: bool = None):
        self.exclude_new_messages = exclude_new_messages
        self.ranges = ranges


@register
class ChannelParticipant(TLObject):
    """
    TL: channelParticipant  (0xc00c07c0)
    Type: ChannelParticipant

    user_id: long
    date: int
    """
    CONSTRUCTOR_ID = 0xc00c07c0
    QUALNAME = 'channelParticipant'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('date', 'date', 'int'),
    )

    def __init__(self, user_id: int, date: int):
        self.user_id = user_id
        self.date = date


@register
class ChannelParticipantSelf(TLObject):
    """
    TL: channelParticipantSelf  (0x28a8bc67)
    Type: ChannelParticipant

    user_id: long
    inviter_id: long
    date: int
    """
    CONSTRUCTOR_ID = 0x28a8bc67
    QUALNAME = 'channelParticipantSelf'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('inviter_id', 'inviter_id', 'long'),
        ('date', 'date', 'int'),
    )

    def __init__(self, user_id: int, inviter_id: int, date: int):
        self.user_id = user_id
        self.inviter_id = inviter_id
        self.date = date


@register
class ChannelParticipantCreator(TLObject):
    """
    TL: channelParticipantCreator  (0x2fe601d3)
    Type: ChannelParticipant

    user_id: long
    admin_rights: ChatAdminRights
    rank: flags.0?string
    """
    CONSTRUCTOR_ID = 0x2fe601d3
    QUALNAME = 'channelParticipantCreator'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('user_id', 'user_id', 'long'),
        ('admin_rights', 'admin_rights', 'ChatAdminRights'),
        ('rank', 'rank', 'flags.0?string'),
    )

    def __init__(self, user_id: int, admin_rights: 'TLObject', rank: str = None):
        self.user_id = user_id
        self.admin_rights = admin_rights
        self.rank = rank


@register
class ChannelParticipantAdmin(TLObject):
    """
    TL: channelParticipantAdmin  (0x34c3bb53)
    Type: ChannelParticipant

    can_edit: flags.0?true
    is_self: flags.1?true
    user_id: long
    inviter_id: flags.1?long
    promoted_by: long
    date: int
    admin_rights: ChatAdminRights
    rank: flags.2?string
    """
    CONSTRUCTOR_ID = 0x34c3bb53
    QUALNAME = 'channelParticipantAdmin'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('can_edit', 'can_edit', 'flags.0?true'),
        ('is_self', 'self', 'flags.1?true'),
        ('user_id', 'user_id', 'long'),
        ('inviter_id', 'inviter_id', 'flags.1?long'),
        ('promoted_by', 'promoted_by', 'long'),
        ('date', 'date', 'int'),
        ('admin_rights', 'admin_rights', 'ChatAdminRights'),
        ('rank', 'rank', 'flags.2?string'),
    )

    def __init__(self, user_id: int, promoted_by: int, date: int, admin_rights: 'TLObject', can_edit: bool = None, is_self: bool = None, inviter_id: int = None, rank: str = None):
        self.can_edit = can_edit
        self.is_self = is_self
        self.user_id = user_id
        self.inviter_id = inviter_id
        self.promoted_by = promoted_by
        self.date = date
        self.admin_rights = admin_rights
        self.rank = rank


@register
class ChannelParticipantBanned(TLObject):
    """
    TL: channelParticipantBanned  (0x6df8014e)
    Type: ChannelParticipant

    left: flags.0?true
    peer: Peer
    kicked_by: long
    date: int
    banned_rights: ChatBannedRights
    """
    CONSTRUCTOR_ID = 0x6df8014e
    QUALNAME = 'channelParticipantBanned'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('left', 'left', 'flags.0?true'),
        ('peer', 'peer', 'Peer'),
        ('kicked_by', 'kicked_by', 'long'),
        ('date', 'date', 'int'),
        ('banned_rights', 'banned_rights', 'ChatBannedRights'),
    )

    def __init__(self, peer: 'TLObject', kicked_by: int, date: int, banned_rights: 'TLObject', left: bool = None):
        self.left = left
        self.peer = peer
        self.kicked_by = kicked_by
        self.date = date
        self.banned_rights = banned_rights


@register
class ChannelParticipantLeft(TLObject):
    """
    TL: channelParticipantLeft  (0x1b03f006)
    Type: ChannelParticipant

    peer: Peer
    """
    CONSTRUCTOR_ID = 0x1b03f006
    QUALNAME = 'channelParticipantLeft'
    _PARAMS = (
        ('peer', 'peer', 'Peer'),
    )

    def __init__(self, peer: 'TLObject'):
        self.peer = peer


@register
class ChannelParticipantsRecent(TLObject):
    """
    TL: channelParticipantsRecent  (0xde3f3c79)
    Type: ChannelParticipantsFilter
    """
    CONSTRUCTOR_ID = 0xde3f3c79
    QUALNAME = 'channelParticipantsRecent'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class ChannelParticipantsAdmins(TLObject):
    """
    TL: channelParticipantsAdmins  (0xb4608969)
    Type: ChannelParticipantsFilter
    """
    CONSTRUCTOR_ID = 0xb4608969
    QUALNAME = 'channelParticipantsAdmins'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class ChannelParticipantsKicked(TLObject):
    """
    TL: channelParticipantsKicked  (0xa3b54985)
    Type: ChannelParticipantsFilter

    q: string
    """
    CONSTRUCTOR_ID = 0xa3b54985
    QUALNAME = 'channelParticipantsKicked'
    _PARAMS = (
        ('q', 'q', 'string'),
    )

    def __init__(self, q: str):
        self.q = q


@register
class ChannelParticipantsBots(TLObject):
    """
    TL: channelParticipantsBots  (0xb0d1865b)
    Type: ChannelParticipantsFilter
    """
    CONSTRUCTOR_ID = 0xb0d1865b
    QUALNAME = 'channelParticipantsBots'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class ChannelParticipantsBanned(TLObject):
    """
    TL: channelParticipantsBanned  (0x1427a5e1)
    Type: ChannelParticipantsFilter

    q: string
    """
    CONSTRUCTOR_ID = 0x1427a5e1
    QUALNAME = 'channelParticipantsBanned'
    _PARAMS = (
        ('q', 'q', 'string'),
    )

    def __init__(self, q: str):
        self.q = q


@register
class ChannelParticipantsSearch(TLObject):
    """
    TL: channelParticipantsSearch  (0x0656ac4b)
    Type: ChannelParticipantsFilter

    q: string
    """
    CONSTRUCTOR_ID = 0x0656ac4b
    QUALNAME = 'channelParticipantsSearch'
    _PARAMS = (
        ('q', 'q', 'string'),
    )

    def __init__(self, q: str):
        self.q = q


@register
class ChannelParticipantsContacts(TLObject):
    """
    TL: channelParticipantsContacts  (0xbb6ae88d)
    Type: ChannelParticipantsFilter

    q: string
    """
    CONSTRUCTOR_ID = 0xbb6ae88d
    QUALNAME = 'channelParticipantsContacts'
    _PARAMS = (
        ('q', 'q', 'string'),
    )

    def __init__(self, q: str):
        self.q = q


@register
class ChannelParticipantsMentions(TLObject):
    """
    TL: channelParticipantsMentions  (0xe04b5ceb)
    Type: ChannelParticipantsFilter

    q: flags.0?string
    top_msg_id: flags.1?int
    """
    CONSTRUCTOR_ID = 0xe04b5ceb
    QUALNAME = 'channelParticipantsMentions'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('q', 'q', 'flags.0?string'),
        ('top_msg_id', 'top_msg_id', 'flags.1?int'),
    )

    def __init__(self, q: str = None, top_msg_id: int = None):
        self.q = q
        self.top_msg_id = top_msg_id


@register
class InputBotInlineMessageMediaAuto(TLObject):
    """
    TL: inputBotInlineMessageMediaAuto  (0x3380c786)
    Type: InputBotInlineMessage

    message: string
    entities: flags.1?Vector<MessageEntity>
    reply_markup: flags.2?ReplyMarkup
    """
    CONSTRUCTOR_ID = 0x3380c786
    QUALNAME = 'inputBotInlineMessageMediaAuto'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('message', 'message', 'string'),
        ('entities', 'entities', 'flags.1?Vector<MessageEntity>'),
        ('reply_markup', 'reply_markup', 'flags.2?ReplyMarkup'),
    )

    def __init__(self, message: str, entities: list = None, reply_markup: 'TLObject' = None):
        self.message = message
        self.entities = entities
        self.reply_markup = reply_markup


@register
class InputBotInlineMessageText(TLObject):
    """
    TL: inputBotInlineMessageText  (0x3dcd7a87)
    Type: InputBotInlineMessage

    no_webpage: flags.0?true
    message: string
    entities: flags.1?Vector<MessageEntity>
    reply_markup: flags.2?ReplyMarkup
    """
    CONSTRUCTOR_ID = 0x3dcd7a87
    QUALNAME = 'inputBotInlineMessageText'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('no_webpage', 'no_webpage', 'flags.0?true'),
        ('message', 'message', 'string'),
        ('entities', 'entities', 'flags.1?Vector<MessageEntity>'),
        ('reply_markup', 'reply_markup', 'flags.2?ReplyMarkup'),
    )

    def __init__(self, message: str, no_webpage: bool = None, entities: list = None, reply_markup: 'TLObject' = None):
        self.no_webpage = no_webpage
        self.message = message
        self.entities = entities
        self.reply_markup = reply_markup


@register
class InputBotInlineMessageMediaGeo(TLObject):
    """
    TL: inputBotInlineMessageMediaGeo  (0x96929a85)
    Type: InputBotInlineMessage

    geo_point: InputGeoPoint
    heading: flags.0?int
    period: flags.1?int
    proximity_notification_radius: flags.3?int
    reply_markup: flags.2?ReplyMarkup
    """
    CONSTRUCTOR_ID = 0x96929a85
    QUALNAME = 'inputBotInlineMessageMediaGeo'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('geo_point', 'geo_point', 'InputGeoPoint'),
        ('heading', 'heading', 'flags.0?int'),
        ('period', 'period', 'flags.1?int'),
        ('proximity_notification_radius', 'proximity_notification_radius', 'flags.3?int'),
        ('reply_markup', 'reply_markup', 'flags.2?ReplyMarkup'),
    )

    def __init__(self, geo_point: 'TLObject', heading: int = None, period: int = None, proximity_notification_radius: int = None, reply_markup: 'TLObject' = None):
        self.geo_point = geo_point
        self.heading = heading
        self.period = period
        self.proximity_notification_radius = proximity_notification_radius
        self.reply_markup = reply_markup


@register
class InputBotInlineMessageMediaVenue(TLObject):
    """
    TL: inputBotInlineMessageMediaVenue  (0x417bbf11)
    Type: InputBotInlineMessage

    geo_point: InputGeoPoint
    title: string
    address: string
    provider: string
    venue_id: string
    venue_type: string
    reply_markup: flags.2?ReplyMarkup
    """
    CONSTRUCTOR_ID = 0x417bbf11
    QUALNAME = 'inputBotInlineMessageMediaVenue'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('geo_point', 'geo_point', 'InputGeoPoint'),
        ('title', 'title', 'string'),
        ('address', 'address', 'string'),
        ('provider', 'provider', 'string'),
        ('venue_id', 'venue_id', 'string'),
        ('venue_type', 'venue_type', 'string'),
        ('reply_markup', 'reply_markup', 'flags.2?ReplyMarkup'),
    )

    def __init__(self, geo_point: 'TLObject', title: str, address: str, provider: str, venue_id: str, venue_type: str, reply_markup: 'TLObject' = None):
        self.geo_point = geo_point
        self.title = title
        self.address = address
        self.provider = provider
        self.venue_id = venue_id
        self.venue_type = venue_type
        self.reply_markup = reply_markup


@register
class InputBotInlineMessageMediaContact(TLObject):
    """
    TL: inputBotInlineMessageMediaContact  (0xa6edbffd)
    Type: InputBotInlineMessage

    phone_number: string
    first_name: string
    last_name: string
    vcard: string
    reply_markup: flags.2?ReplyMarkup
    """
    CONSTRUCTOR_ID = 0xa6edbffd
    QUALNAME = 'inputBotInlineMessageMediaContact'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('phone_number', 'phone_number', 'string'),
        ('first_name', 'first_name', 'string'),
        ('last_name', 'last_name', 'string'),
        ('vcard', 'vcard', 'string'),
        ('reply_markup', 'reply_markup', 'flags.2?ReplyMarkup'),
    )

    def __init__(self, phone_number: str, first_name: str, last_name: str, vcard: str, reply_markup: 'TLObject' = None):
        self.phone_number = phone_number
        self.first_name = first_name
        self.last_name = last_name
        self.vcard = vcard
        self.reply_markup = reply_markup


@register
class InputBotInlineMessageGame(TLObject):
    """
    TL: inputBotInlineMessageGame  (0x4b425864)
    Type: InputBotInlineMessage

    reply_markup: flags.2?ReplyMarkup
    """
    CONSTRUCTOR_ID = 0x4b425864
    QUALNAME = 'inputBotInlineMessageGame'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('reply_markup', 'reply_markup', 'flags.2?ReplyMarkup'),
    )

    def __init__(self, reply_markup: 'TLObject' = None):
        self.reply_markup = reply_markup


@register
class InputBotInlineMessageMediaInvoice(TLObject):
    """
    TL: inputBotInlineMessageMediaInvoice  (0xd7e78225)
    Type: InputBotInlineMessage

    title: string
    description: string
    photo: flags.0?InputWebDocument
    invoice: Invoice
    payload: bytes
    provider: string
    provider_data: DataJSON
    reply_markup: flags.2?ReplyMarkup
    """
    CONSTRUCTOR_ID = 0xd7e78225
    QUALNAME = 'inputBotInlineMessageMediaInvoice'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('title', 'title', 'string'),
        ('description', 'description', 'string'),
        ('photo', 'photo', 'flags.0?InputWebDocument'),
        ('invoice', 'invoice', 'Invoice'),
        ('payload', 'payload', 'bytes'),
        ('provider', 'provider', 'string'),
        ('provider_data', 'provider_data', 'DataJSON'),
        ('reply_markup', 'reply_markup', 'flags.2?ReplyMarkup'),
    )

    def __init__(self, title: str, description: str, invoice: 'TLObject', payload: bytes, provider: str, provider_data: 'TLObject', photo: 'TLObject' = None, reply_markup: 'TLObject' = None):
        self.title = title
        self.description = description
        self.photo = photo
        self.invoice = invoice
        self.payload = payload
        self.provider = provider
        self.provider_data = provider_data
        self.reply_markup = reply_markup


@register
class InputBotInlineResult(TLObject):
    """
    TL: inputBotInlineResult  (0x88bf9319)
    Type: InputBotInlineResult

    id: string
    type: string
    title: flags.1?string
    description: flags.2?string
    url: flags.3?string
    thumb: flags.4?InputWebDocument
    content: flags.5?InputWebDocument
    send_message: InputBotInlineMessage
    """
    CONSTRUCTOR_ID = 0x88bf9319
    QUALNAME = 'inputBotInlineResult'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('id', 'id', 'string'),
        ('type', 'type', 'string'),
        ('title', 'title', 'flags.1?string'),
        ('description', 'description', 'flags.2?string'),
        ('url', 'url', 'flags.3?string'),
        ('thumb', 'thumb', 'flags.4?InputWebDocument'),
        ('content', 'content', 'flags.5?InputWebDocument'),
        ('send_message', 'send_message', 'InputBotInlineMessage'),
    )

    def __init__(self, id: str, type: str, send_message: 'TLObject', title: str = None, description: str = None, url: str = None, thumb: 'TLObject' = None, content: 'TLObject' = None):
        self.id = id
        self.type = type
        self.title = title
        self.description = description
        self.url = url
        self.thumb = thumb
        self.content = content
        self.send_message = send_message


@register
class InputBotInlineResultPhoto(TLObject):
    """
    TL: inputBotInlineResultPhoto  (0xa8d864a7)
    Type: InputBotInlineResult

    id: string
    type: string
    photo: InputPhoto
    send_message: InputBotInlineMessage
    """
    CONSTRUCTOR_ID = 0xa8d864a7
    QUALNAME = 'inputBotInlineResultPhoto'
    _PARAMS = (
        ('id', 'id', 'string'),
        ('type', 'type', 'string'),
        ('photo', 'photo', 'InputPhoto'),
        ('send_message', 'send_message', 'InputBotInlineMessage'),
    )

    def __init__(self, id: str, type: str, photo: 'TLObject', send_message: 'TLObject'):
        self.id = id
        self.type = type
        self.photo = photo
        self.send_message = send_message


@register
class InputBotInlineResultDocument(TLObject):
    """
    TL: inputBotInlineResultDocument  (0xfff8fdc4)
    Type: InputBotInlineResult

    id: string
    type: string
    title: flags.1?string
    description: flags.2?string
    document: InputDocument
    send_message: InputBotInlineMessage
    """
    CONSTRUCTOR_ID = 0xfff8fdc4
    QUALNAME = 'inputBotInlineResultDocument'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('id', 'id', 'string'),
        ('type', 'type', 'string'),
        ('title', 'title', 'flags.1?string'),
        ('description', 'description', 'flags.2?string'),
        ('document', 'document', 'InputDocument'),
        ('send_message', 'send_message', 'InputBotInlineMessage'),
    )

    def __init__(self, id: str, type: str, document: 'TLObject', send_message: 'TLObject', title: str = None, description: str = None):
        self.id = id
        self.type = type
        self.title = title
        self.description = description
        self.document = document
        self.send_message = send_message


@register
class InputBotInlineResultGame(TLObject):
    """
    TL: inputBotInlineResultGame  (0x4fa417f2)
    Type: InputBotInlineResult

    id: string
    short_name: string
    send_message: InputBotInlineMessage
    """
    CONSTRUCTOR_ID = 0x4fa417f2
    QUALNAME = 'inputBotInlineResultGame'
    _PARAMS = (
        ('id', 'id', 'string'),
        ('short_name', 'short_name', 'string'),
        ('send_message', 'send_message', 'InputBotInlineMessage'),
    )

    def __init__(self, id: str, short_name: str, send_message: 'TLObject'):
        self.id = id
        self.short_name = short_name
        self.send_message = send_message


@register
class BotInlineMessageMediaAuto(TLObject):
    """
    TL: botInlineMessageMediaAuto  (0x764cf810)
    Type: BotInlineMessage

    message: string
    entities: flags.1?Vector<MessageEntity>
    reply_markup: flags.2?ReplyMarkup
    """
    CONSTRUCTOR_ID = 0x764cf810
    QUALNAME = 'botInlineMessageMediaAuto'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('message', 'message', 'string'),
        ('entities', 'entities', 'flags.1?Vector<MessageEntity>'),
        ('reply_markup', 'reply_markup', 'flags.2?ReplyMarkup'),
    )

    def __init__(self, message: str, entities: list = None, reply_markup: 'TLObject' = None):
        self.message = message
        self.entities = entities
        self.reply_markup = reply_markup


@register
class BotInlineMessageText(TLObject):
    """
    TL: botInlineMessageText  (0x8c7f65e2)
    Type: BotInlineMessage

    no_webpage: flags.0?true
    message: string
    entities: flags.1?Vector<MessageEntity>
    reply_markup: flags.2?ReplyMarkup
    """
    CONSTRUCTOR_ID = 0x8c7f65e2
    QUALNAME = 'botInlineMessageText'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('no_webpage', 'no_webpage', 'flags.0?true'),
        ('message', 'message', 'string'),
        ('entities', 'entities', 'flags.1?Vector<MessageEntity>'),
        ('reply_markup', 'reply_markup', 'flags.2?ReplyMarkup'),
    )

    def __init__(self, message: str, no_webpage: bool = None, entities: list = None, reply_markup: 'TLObject' = None):
        self.no_webpage = no_webpage
        self.message = message
        self.entities = entities
        self.reply_markup = reply_markup


@register
class BotInlineMessageMediaGeo(TLObject):
    """
    TL: botInlineMessageMediaGeo  (0x051846fd)
    Type: BotInlineMessage

    geo: GeoPoint
    heading: flags.0?int
    period: flags.1?int
    proximity_notification_radius: flags.3?int
    reply_markup: flags.2?ReplyMarkup
    """
    CONSTRUCTOR_ID = 0x051846fd
    QUALNAME = 'botInlineMessageMediaGeo'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('geo', 'geo', 'GeoPoint'),
        ('heading', 'heading', 'flags.0?int'),
        ('period', 'period', 'flags.1?int'),
        ('proximity_notification_radius', 'proximity_notification_radius', 'flags.3?int'),
        ('reply_markup', 'reply_markup', 'flags.2?ReplyMarkup'),
    )

    def __init__(self, geo: 'TLObject', heading: int = None, period: int = None, proximity_notification_radius: int = None, reply_markup: 'TLObject' = None):
        self.geo = geo
        self.heading = heading
        self.period = period
        self.proximity_notification_radius = proximity_notification_radius
        self.reply_markup = reply_markup


@register
class BotInlineMessageMediaVenue(TLObject):
    """
    TL: botInlineMessageMediaVenue  (0x8a86659c)
    Type: BotInlineMessage

    geo: GeoPoint
    title: string
    address: string
    provider: string
    venue_id: string
    venue_type: string
    reply_markup: flags.2?ReplyMarkup
    """
    CONSTRUCTOR_ID = 0x8a86659c
    QUALNAME = 'botInlineMessageMediaVenue'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('geo', 'geo', 'GeoPoint'),
        ('title', 'title', 'string'),
        ('address', 'address', 'string'),
        ('provider', 'provider', 'string'),
        ('venue_id', 'venue_id', 'string'),
        ('venue_type', 'venue_type', 'string'),
        ('reply_markup', 'reply_markup', 'flags.2?ReplyMarkup'),
    )

    def __init__(self, geo: 'TLObject', title: str, address: str, provider: str, venue_id: str, venue_type: str, reply_markup: 'TLObject' = None):
        self.geo = geo
        self.title = title
        self.address = address
        self.provider = provider
        self.venue_id = venue_id
        self.venue_type = venue_type
        self.reply_markup = reply_markup


@register
class BotInlineMessageMediaContact(TLObject):
    """
    TL: botInlineMessageMediaContact  (0x18d1cdc2)
    Type: BotInlineMessage

    phone_number: string
    first_name: string
    last_name: string
    vcard: string
    reply_markup: flags.2?ReplyMarkup
    """
    CONSTRUCTOR_ID = 0x18d1cdc2
    QUALNAME = 'botInlineMessageMediaContact'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('phone_number', 'phone_number', 'string'),
        ('first_name', 'first_name', 'string'),
        ('last_name', 'last_name', 'string'),
        ('vcard', 'vcard', 'string'),
        ('reply_markup', 'reply_markup', 'flags.2?ReplyMarkup'),
    )

    def __init__(self, phone_number: str, first_name: str, last_name: str, vcard: str, reply_markup: 'TLObject' = None):
        self.phone_number = phone_number
        self.first_name = first_name
        self.last_name = last_name
        self.vcard = vcard
        self.reply_markup = reply_markup


@register
class BotInlineMessageMediaInvoice(TLObject):
    """
    TL: botInlineMessageMediaInvoice  (0x354a9b09)
    Type: BotInlineMessage

    shipping_address_requested: flags.1?true
    test: flags.3?true
    title: string
    description: string
    photo: flags.0?WebDocument
    currency: string
    total_amount: long
    reply_markup: flags.2?ReplyMarkup
    """
    CONSTRUCTOR_ID = 0x354a9b09
    QUALNAME = 'botInlineMessageMediaInvoice'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('shipping_address_requested', 'shipping_address_requested', 'flags.1?true'),
        ('test', 'test', 'flags.3?true'),
        ('title', 'title', 'string'),
        ('description', 'description', 'string'),
        ('photo', 'photo', 'flags.0?WebDocument'),
        ('currency', 'currency', 'string'),
        ('total_amount', 'total_amount', 'long'),
        ('reply_markup', 'reply_markup', 'flags.2?ReplyMarkup'),
    )

    def __init__(self, title: str, description: str, currency: str, total_amount: int, shipping_address_requested: bool = None, test: bool = None, photo: 'TLObject' = None, reply_markup: 'TLObject' = None):
        self.shipping_address_requested = shipping_address_requested
        self.test = test
        self.title = title
        self.description = description
        self.photo = photo
        self.currency = currency
        self.total_amount = total_amount
        self.reply_markup = reply_markup


@register
class BotInlineResult(TLObject):
    """
    TL: botInlineResult  (0x11965f3a)
    Type: BotInlineResult

    id: string
    type: string
    title: flags.1?string
    description: flags.2?string
    url: flags.3?string
    thumb: flags.4?WebDocument
    content: flags.5?WebDocument
    send_message: BotInlineMessage
    """
    CONSTRUCTOR_ID = 0x11965f3a
    QUALNAME = 'botInlineResult'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('id', 'id', 'string'),
        ('type', 'type', 'string'),
        ('title', 'title', 'flags.1?string'),
        ('description', 'description', 'flags.2?string'),
        ('url', 'url', 'flags.3?string'),
        ('thumb', 'thumb', 'flags.4?WebDocument'),
        ('content', 'content', 'flags.5?WebDocument'),
        ('send_message', 'send_message', 'BotInlineMessage'),
    )

    def __init__(self, id: str, type: str, send_message: 'TLObject', title: str = None, description: str = None, url: str = None, thumb: 'TLObject' = None, content: 'TLObject' = None):
        self.id = id
        self.type = type
        self.title = title
        self.description = description
        self.url = url
        self.thumb = thumb
        self.content = content
        self.send_message = send_message


@register
class BotInlineMediaResult(TLObject):
    """
    TL: botInlineMediaResult  (0x17db940b)
    Type: BotInlineResult

    id: string
    type: string
    photo: flags.0?Photo
    document: flags.1?Document
    title: flags.2?string
    description: flags.3?string
    send_message: BotInlineMessage
    """
    CONSTRUCTOR_ID = 0x17db940b
    QUALNAME = 'botInlineMediaResult'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('id', 'id', 'string'),
        ('type', 'type', 'string'),
        ('photo', 'photo', 'flags.0?Photo'),
        ('document', 'document', 'flags.1?Document'),
        ('title', 'title', 'flags.2?string'),
        ('description', 'description', 'flags.3?string'),
        ('send_message', 'send_message', 'BotInlineMessage'),
    )

    def __init__(self, id: str, type: str, send_message: 'TLObject', photo: 'TLObject' = None, document: 'TLObject' = None, title: str = None, description: str = None):
        self.id = id
        self.type = type
        self.photo = photo
        self.document = document
        self.title = title
        self.description = description
        self.send_message = send_message


@register
class ExportedMessageLink(TLObject):
    """
    TL: exportedMessageLink  (0x5dab1af4)
    Type: ExportedMessageLink

    link: string
    html: string
    """
    CONSTRUCTOR_ID = 0x5dab1af4
    QUALNAME = 'exportedMessageLink'
    _PARAMS = (
        ('link', 'link', 'string'),
        ('html', 'html', 'string'),
    )

    def __init__(self, link: str, html: str):
        self.link = link
        self.html = html


@register
class MessageFwdHeader(TLObject):
    """
    TL: messageFwdHeader  (0x5f777dce)
    Type: MessageFwdHeader

    imported: flags.7?true
    from_id: flags.0?Peer
    from_name: flags.5?string
    date: int
    channel_post: flags.2?int
    post_author: flags.3?string
    saved_from_peer: flags.4?Peer
    saved_from_msg_id: flags.4?int
    psa_type: flags.6?string
    """
    CONSTRUCTOR_ID = 0x5f777dce
    QUALNAME = 'messageFwdHeader'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('imported', 'imported', 'flags.7?true'),
        ('from_id', 'from_id', 'flags.0?Peer'),
        ('from_name', 'from_name', 'flags.5?string'),
        ('date', 'date', 'int'),
        ('channel_post', 'channel_post', 'flags.2?int'),
        ('post_author', 'post_author', 'flags.3?string'),
        ('saved_from_peer', 'saved_from_peer', 'flags.4?Peer'),
        ('saved_from_msg_id', 'saved_from_msg_id', 'flags.4?int'),
        ('psa_type', 'psa_type', 'flags.6?string'),
    )

    def __init__(self, date: int, imported: bool = None, from_id: 'TLObject' = None, from_name: str = None, channel_post: int = None, post_author: str = None, saved_from_peer: 'TLObject' = None, saved_from_msg_id: int = None, psa_type: str = None):
        self.imported = imported
        self.from_id = from_id
        self.from_name = from_name
        self.date = date
        self.channel_post = channel_post
        self.post_author = post_author
        self.saved_from_peer = saved_from_peer
        self.saved_from_msg_id = saved_from_msg_id
        self.psa_type = psa_type


@register
class InputBotInlineMessageID(TLObject):
    """
    TL: inputBotInlineMessageID  (0x890c3d89)
    Type: InputBotInlineMessageID

    dc_id: int
    id: long
    access_hash: long
    """
    CONSTRUCTOR_ID = 0x890c3d89
    QUALNAME = 'inputBotInlineMessageID'
    _PARAMS = (
        ('dc_id', 'dc_id', 'int'),
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
    )

    def __init__(self, dc_id: int, id: int, access_hash: int):
        self.dc_id = dc_id
        self.id = id
        self.access_hash = access_hash


@register
class InputBotInlineMessageID64(TLObject):
    """
    TL: inputBotInlineMessageID64  (0xb6d915d7)
    Type: InputBotInlineMessageID

    dc_id: int
    owner_id: long
    id: int
    access_hash: long
    """
    CONSTRUCTOR_ID = 0xb6d915d7
    QUALNAME = 'inputBotInlineMessageID64'
    _PARAMS = (
        ('dc_id', 'dc_id', 'int'),
        ('owner_id', 'owner_id', 'long'),
        ('id', 'id', 'int'),
        ('access_hash', 'access_hash', 'long'),
    )

    def __init__(self, dc_id: int, owner_id: int, id: int, access_hash: int):
        self.dc_id = dc_id
        self.owner_id = owner_id
        self.id = id
        self.access_hash = access_hash


@register
class InlineBotSwitchPM(TLObject):
    """
    TL: inlineBotSwitchPM  (0x3c20629f)
    Type: InlineBotSwitchPM

    text: string
    start_param: string
    """
    CONSTRUCTOR_ID = 0x3c20629f
    QUALNAME = 'inlineBotSwitchPM'
    _PARAMS = (
        ('text', 'text', 'string'),
        ('start_param', 'start_param', 'string'),
    )

    def __init__(self, text: str, start_param: str):
        self.text = text
        self.start_param = start_param


@register
class TopPeer(TLObject):
    """
    TL: topPeer  (0xedcdc05b)
    Type: TopPeer

    peer: Peer
    rating: double
    """
    CONSTRUCTOR_ID = 0xedcdc05b
    QUALNAME = 'topPeer'
    _PARAMS = (
        ('peer', 'peer', 'Peer'),
        ('rating', 'rating', 'double'),
    )

    def __init__(self, peer: 'TLObject', rating: float):
        self.peer = peer
        self.rating = rating


@register
class TopPeerCategoryBotsPM(TLObject):
    """
    TL: topPeerCategoryBotsPM  (0xab661b5b)
    Type: TopPeerCategory
    """
    CONSTRUCTOR_ID = 0xab661b5b
    QUALNAME = 'topPeerCategoryBotsPM'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class TopPeerCategoryBotsInline(TLObject):
    """
    TL: topPeerCategoryBotsInline  (0x148677e2)
    Type: TopPeerCategory
    """
    CONSTRUCTOR_ID = 0x148677e2
    QUALNAME = 'topPeerCategoryBotsInline'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class TopPeerCategoryCorrespondents(TLObject):
    """
    TL: topPeerCategoryCorrespondents  (0x0637b7ed)
    Type: TopPeerCategory
    """
    CONSTRUCTOR_ID = 0x0637b7ed
    QUALNAME = 'topPeerCategoryCorrespondents'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class TopPeerCategoryGroups(TLObject):
    """
    TL: topPeerCategoryGroups  (0xbd17a14a)
    Type: TopPeerCategory
    """
    CONSTRUCTOR_ID = 0xbd17a14a
    QUALNAME = 'topPeerCategoryGroups'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class TopPeerCategoryChannels(TLObject):
    """
    TL: topPeerCategoryChannels  (0x161d9628)
    Type: TopPeerCategory
    """
    CONSTRUCTOR_ID = 0x161d9628
    QUALNAME = 'topPeerCategoryChannels'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class TopPeerCategoryPhoneCalls(TLObject):
    """
    TL: topPeerCategoryPhoneCalls  (0x1e76a78c)
    Type: TopPeerCategory
    """
    CONSTRUCTOR_ID = 0x1e76a78c
    QUALNAME = 'topPeerCategoryPhoneCalls'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class TopPeerCategoryForwardUsers(TLObject):
    """
    TL: topPeerCategoryForwardUsers  (0xa8406ca9)
    Type: TopPeerCategory
    """
    CONSTRUCTOR_ID = 0xa8406ca9
    QUALNAME = 'topPeerCategoryForwardUsers'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class TopPeerCategoryForwardChats(TLObject):
    """
    TL: topPeerCategoryForwardChats  (0xfbeec0f0)
    Type: TopPeerCategory
    """
    CONSTRUCTOR_ID = 0xfbeec0f0
    QUALNAME = 'topPeerCategoryForwardChats'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class TopPeerCategoryPeers(TLObject):
    """
    TL: topPeerCategoryPeers  (0xfb834291)
    Type: TopPeerCategoryPeers

    category: TopPeerCategory
    count: int
    peers: Vector<TopPeer>
    """
    CONSTRUCTOR_ID = 0xfb834291
    QUALNAME = 'topPeerCategoryPeers'
    _PARAMS = (
        ('category', 'category', 'TopPeerCategory'),
        ('count', 'count', 'int'),
        ('peers', 'peers', 'Vector<TopPeer>'),
    )

    def __init__(self, category: 'TLObject', count: int, peers: list):
        self.category = category
        self.count = count
        self.peers = peers


@register
class DraftMessageEmpty(TLObject):
    """
    TL: draftMessageEmpty  (0x1b0c841a)
    Type: DraftMessage

    date: flags.0?int
    """
    CONSTRUCTOR_ID = 0x1b0c841a
    QUALNAME = 'draftMessageEmpty'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('date', 'date', 'flags.0?int'),
    )

    def __init__(self, date: int = None):
        self.date = date


@register
class DraftMessage(TLObject):
    """
    TL: draftMessage  (0xfd8e711f)
    Type: DraftMessage

    no_webpage: flags.1?true
    reply_to_msg_id: flags.0?int
    message: string
    entities: flags.3?Vector<MessageEntity>
    date: int
    """
    CONSTRUCTOR_ID = 0xfd8e711f
    QUALNAME = 'draftMessage'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('no_webpage', 'no_webpage', 'flags.1?true'),
        ('reply_to_msg_id', 'reply_to_msg_id', 'flags.0?int'),
        ('message', 'message', 'string'),
        ('entities', 'entities', 'flags.3?Vector<MessageEntity>'),
        ('date', 'date', 'int'),
    )

    def __init__(self, message: str, date: int, no_webpage: bool = None, reply_to_msg_id: int = None, entities: list = None):
        self.no_webpage = no_webpage
        self.reply_to_msg_id = reply_to_msg_id
        self.message = message
        self.entities = entities
        self.date = date


@register
class StickerSetCovered(TLObject):
    """
    TL: stickerSetCovered  (0x6410a5d2)
    Type: StickerSetCovered

    set: StickerSet
    cover: Document
    """
    CONSTRUCTOR_ID = 0x6410a5d2
    QUALNAME = 'stickerSetCovered'
    _PARAMS = (
        ('set', 'set', 'StickerSet'),
        ('cover', 'cover', 'Document'),
    )

    def __init__(self, set: 'TLObject', cover: 'TLObject'):
        self.set = set
        self.cover = cover


@register
class StickerSetMultiCovered(TLObject):
    """
    TL: stickerSetMultiCovered  (0x3407e51b)
    Type: StickerSetCovered

    set: StickerSet
    covers: Vector<Document>
    """
    CONSTRUCTOR_ID = 0x3407e51b
    QUALNAME = 'stickerSetMultiCovered'
    _PARAMS = (
        ('set', 'set', 'StickerSet'),
        ('covers', 'covers', 'Vector<Document>'),
    )

    def __init__(self, set: 'TLObject', covers: list):
        self.set = set
        self.covers = covers


@register
class MaskCoords(TLObject):
    """
    TL: maskCoords  (0xaed6dbb2)
    Type: MaskCoords

    n: int
    x: double
    y: double
    zoom: double
    """
    CONSTRUCTOR_ID = 0xaed6dbb2
    QUALNAME = 'maskCoords'
    _PARAMS = (
        ('n', 'n', 'int'),
        ('x', 'x', 'double'),
        ('y', 'y', 'double'),
        ('zoom', 'zoom', 'double'),
    )

    def __init__(self, n: int, x: float, y: float, zoom: float):
        self.n = n
        self.x = x
        self.y = y
        self.zoom = zoom


@register
class InputStickeredMediaPhoto(TLObject):
    """
    TL: inputStickeredMediaPhoto  (0x4a992157)
    Type: InputStickeredMedia

    id: InputPhoto
    """
    CONSTRUCTOR_ID = 0x4a992157
    QUALNAME = 'inputStickeredMediaPhoto'
    _PARAMS = (
        ('id', 'id', 'InputPhoto'),
    )

    def __init__(self, id: 'TLObject'):
        self.id = id


@register
class InputStickeredMediaDocument(TLObject):
    """
    TL: inputStickeredMediaDocument  (0x0438865b)
    Type: InputStickeredMedia

    id: InputDocument
    """
    CONSTRUCTOR_ID = 0x0438865b
    QUALNAME = 'inputStickeredMediaDocument'
    _PARAMS = (
        ('id', 'id', 'InputDocument'),
    )

    def __init__(self, id: 'TLObject'):
        self.id = id


@register
class Game(TLObject):
    """
    TL: game  (0xbdf9653b)
    Type: Game

    id: long
    access_hash: long
    short_name: string
    title: string
    description: string
    photo: Photo
    document: flags.0?Document
    """
    CONSTRUCTOR_ID = 0xbdf9653b
    QUALNAME = 'game'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('short_name', 'short_name', 'string'),
        ('title', 'title', 'string'),
        ('description', 'description', 'string'),
        ('photo', 'photo', 'Photo'),
        ('document', 'document', 'flags.0?Document'),
    )

    def __init__(self, id: int, access_hash: int, short_name: str, title: str, description: str, photo: 'TLObject', document: 'TLObject' = None):
        self.id = id
        self.access_hash = access_hash
        self.short_name = short_name
        self.title = title
        self.description = description
        self.photo = photo
        self.document = document


@register
class InputGameID(TLObject):
    """
    TL: inputGameID  (0x032c3e77)
    Type: InputGame

    id: long
    access_hash: long
    """
    CONSTRUCTOR_ID = 0x032c3e77
    QUALNAME = 'inputGameID'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
    )

    def __init__(self, id: int, access_hash: int):
        self.id = id
        self.access_hash = access_hash


@register
class InputGameShortName(TLObject):
    """
    TL: inputGameShortName  (0xc331e80a)
    Type: InputGame

    bot_id: InputUser
    short_name: string
    """
    CONSTRUCTOR_ID = 0xc331e80a
    QUALNAME = 'inputGameShortName'
    _PARAMS = (
        ('bot_id', 'bot_id', 'InputUser'),
        ('short_name', 'short_name', 'string'),
    )

    def __init__(self, bot_id: 'TLObject', short_name: str):
        self.bot_id = bot_id
        self.short_name = short_name


@register
class HighScore(TLObject):
    """
    TL: highScore  (0x73a379eb)
    Type: HighScore

    pos: int
    user_id: long
    score: int
    """
    CONSTRUCTOR_ID = 0x73a379eb
    QUALNAME = 'highScore'
    _PARAMS = (
        ('pos', 'pos', 'int'),
        ('user_id', 'user_id', 'long'),
        ('score', 'score', 'int'),
    )

    def __init__(self, pos: int, user_id: int, score: int):
        self.pos = pos
        self.user_id = user_id
        self.score = score


@register
class TextEmpty(TLObject):
    """
    TL: textEmpty  (0xdc3d824f)
    Type: RichText
    """
    CONSTRUCTOR_ID = 0xdc3d824f
    QUALNAME = 'textEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class TextPlain(TLObject):
    """
    TL: textPlain  (0x744694e0)
    Type: RichText

    text: string
    """
    CONSTRUCTOR_ID = 0x744694e0
    QUALNAME = 'textPlain'
    _PARAMS = (
        ('text', 'text', 'string'),
    )

    def __init__(self, text: str):
        self.text = text


@register
class TextBold(TLObject):
    """
    TL: textBold  (0x6724abc4)
    Type: RichText

    text: RichText
    """
    CONSTRUCTOR_ID = 0x6724abc4
    QUALNAME = 'textBold'
    _PARAMS = (
        ('text', 'text', 'RichText'),
    )

    def __init__(self, text: 'TLObject'):
        self.text = text


@register
class TextItalic(TLObject):
    """
    TL: textItalic  (0xd912a59c)
    Type: RichText

    text: RichText
    """
    CONSTRUCTOR_ID = 0xd912a59c
    QUALNAME = 'textItalic'
    _PARAMS = (
        ('text', 'text', 'RichText'),
    )

    def __init__(self, text: 'TLObject'):
        self.text = text


@register
class TextUnderline(TLObject):
    """
    TL: textUnderline  (0xc12622c4)
    Type: RichText

    text: RichText
    """
    CONSTRUCTOR_ID = 0xc12622c4
    QUALNAME = 'textUnderline'
    _PARAMS = (
        ('text', 'text', 'RichText'),
    )

    def __init__(self, text: 'TLObject'):
        self.text = text


@register
class TextStrike(TLObject):
    """
    TL: textStrike  (0x9bf8bb95)
    Type: RichText

    text: RichText
    """
    CONSTRUCTOR_ID = 0x9bf8bb95
    QUALNAME = 'textStrike'
    _PARAMS = (
        ('text', 'text', 'RichText'),
    )

    def __init__(self, text: 'TLObject'):
        self.text = text


@register
class TextFixed(TLObject):
    """
    TL: textFixed  (0x6c3f19b9)
    Type: RichText

    text: RichText
    """
    CONSTRUCTOR_ID = 0x6c3f19b9
    QUALNAME = 'textFixed'
    _PARAMS = (
        ('text', 'text', 'RichText'),
    )

    def __init__(self, text: 'TLObject'):
        self.text = text


@register
class TextUrl(TLObject):
    """
    TL: textUrl  (0x3c2884c1)
    Type: RichText

    text: RichText
    url: string
    webpage_id: long
    """
    CONSTRUCTOR_ID = 0x3c2884c1
    QUALNAME = 'textUrl'
    _PARAMS = (
        ('text', 'text', 'RichText'),
        ('url', 'url', 'string'),
        ('webpage_id', 'webpage_id', 'long'),
    )

    def __init__(self, text: 'TLObject', url: str, webpage_id: int):
        self.text = text
        self.url = url
        self.webpage_id = webpage_id


@register
class TextEmail(TLObject):
    """
    TL: textEmail  (0xde5a0dd6)
    Type: RichText

    text: RichText
    email: string
    """
    CONSTRUCTOR_ID = 0xde5a0dd6
    QUALNAME = 'textEmail'
    _PARAMS = (
        ('text', 'text', 'RichText'),
        ('email', 'email', 'string'),
    )

    def __init__(self, text: 'TLObject', email: str):
        self.text = text
        self.email = email


@register
class TextConcat(TLObject):
    """
    TL: textConcat  (0x7e6260d7)
    Type: RichText

    texts: Vector<RichText>
    """
    CONSTRUCTOR_ID = 0x7e6260d7
    QUALNAME = 'textConcat'
    _PARAMS = (
        ('texts', 'texts', 'Vector<RichText>'),
    )

    def __init__(self, texts: list):
        self.texts = texts


@register
class TextSubscript(TLObject):
    """
    TL: textSubscript  (0xed6a8504)
    Type: RichText

    text: RichText
    """
    CONSTRUCTOR_ID = 0xed6a8504
    QUALNAME = 'textSubscript'
    _PARAMS = (
        ('text', 'text', 'RichText'),
    )

    def __init__(self, text: 'TLObject'):
        self.text = text


@register
class TextSuperscript(TLObject):
    """
    TL: textSuperscript  (0xc7fb5e01)
    Type: RichText

    text: RichText
    """
    CONSTRUCTOR_ID = 0xc7fb5e01
    QUALNAME = 'textSuperscript'
    _PARAMS = (
        ('text', 'text', 'RichText'),
    )

    def __init__(self, text: 'TLObject'):
        self.text = text


@register
class TextMarked(TLObject):
    """
    TL: textMarked  (0x034b8621)
    Type: RichText

    text: RichText
    """
    CONSTRUCTOR_ID = 0x034b8621
    QUALNAME = 'textMarked'
    _PARAMS = (
        ('text', 'text', 'RichText'),
    )

    def __init__(self, text: 'TLObject'):
        self.text = text


@register
class TextPhone(TLObject):
    """
    TL: textPhone  (0x1ccb966a)
    Type: RichText

    text: RichText
    phone: string
    """
    CONSTRUCTOR_ID = 0x1ccb966a
    QUALNAME = 'textPhone'
    _PARAMS = (
        ('text', 'text', 'RichText'),
        ('phone', 'phone', 'string'),
    )

    def __init__(self, text: 'TLObject', phone: str):
        self.text = text
        self.phone = phone


@register
class TextImage(TLObject):
    """
    TL: textImage  (0x081ccf4f)
    Type: RichText

    document_id: long
    w: int
    h: int
    """
    CONSTRUCTOR_ID = 0x081ccf4f
    QUALNAME = 'textImage'
    _PARAMS = (
        ('document_id', 'document_id', 'long'),
        ('w', 'w', 'int'),
        ('h', 'h', 'int'),
    )

    def __init__(self, document_id: int, w: int, h: int):
        self.document_id = document_id
        self.w = w
        self.h = h


@register
class TextAnchor(TLObject):
    """
    TL: textAnchor  (0x35553762)
    Type: RichText

    text: RichText
    name: string
    """
    CONSTRUCTOR_ID = 0x35553762
    QUALNAME = 'textAnchor'
    _PARAMS = (
        ('text', 'text', 'RichText'),
        ('name', 'name', 'string'),
    )

    def __init__(self, text: 'TLObject', name: str):
        self.text = text
        self.name = name


@register
class PageBlockUnsupported(TLObject):
    """
    TL: pageBlockUnsupported  (0x13567e8a)
    Type: PageBlock
    """
    CONSTRUCTOR_ID = 0x13567e8a
    QUALNAME = 'pageBlockUnsupported'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class PageBlockTitle(TLObject):
    """
    TL: pageBlockTitle  (0x70abc3fd)
    Type: PageBlock

    text: RichText
    """
    CONSTRUCTOR_ID = 0x70abc3fd
    QUALNAME = 'pageBlockTitle'
    _PARAMS = (
        ('text', 'text', 'RichText'),
    )

    def __init__(self, text: 'TLObject'):
        self.text = text


@register
class PageBlockSubtitle(TLObject):
    """
    TL: pageBlockSubtitle  (0x8ffa9a1f)
    Type: PageBlock

    text: RichText
    """
    CONSTRUCTOR_ID = 0x8ffa9a1f
    QUALNAME = 'pageBlockSubtitle'
    _PARAMS = (
        ('text', 'text', 'RichText'),
    )

    def __init__(self, text: 'TLObject'):
        self.text = text


@register
class PageBlockAuthorDate(TLObject):
    """
    TL: pageBlockAuthorDate  (0xbaafe5e0)
    Type: PageBlock

    author: RichText
    published_date: int
    """
    CONSTRUCTOR_ID = 0xbaafe5e0
    QUALNAME = 'pageBlockAuthorDate'
    _PARAMS = (
        ('author', 'author', 'RichText'),
        ('published_date', 'published_date', 'int'),
    )

    def __init__(self, author: 'TLObject', published_date: int):
        self.author = author
        self.published_date = published_date


@register
class PageBlockHeader(TLObject):
    """
    TL: pageBlockHeader  (0xbfd064ec)
    Type: PageBlock

    text: RichText
    """
    CONSTRUCTOR_ID = 0xbfd064ec
    QUALNAME = 'pageBlockHeader'
    _PARAMS = (
        ('text', 'text', 'RichText'),
    )

    def __init__(self, text: 'TLObject'):
        self.text = text


@register
class PageBlockSubheader(TLObject):
    """
    TL: pageBlockSubheader  (0xf12bb6e1)
    Type: PageBlock

    text: RichText
    """
    CONSTRUCTOR_ID = 0xf12bb6e1
    QUALNAME = 'pageBlockSubheader'
    _PARAMS = (
        ('text', 'text', 'RichText'),
    )

    def __init__(self, text: 'TLObject'):
        self.text = text


@register
class PageBlockParagraph(TLObject):
    """
    TL: pageBlockParagraph  (0x467a0766)
    Type: PageBlock

    text: RichText
    """
    CONSTRUCTOR_ID = 0x467a0766
    QUALNAME = 'pageBlockParagraph'
    _PARAMS = (
        ('text', 'text', 'RichText'),
    )

    def __init__(self, text: 'TLObject'):
        self.text = text


@register
class PageBlockPreformatted(TLObject):
    """
    TL: pageBlockPreformatted  (0xc070d93e)
    Type: PageBlock

    text: RichText
    language: string
    """
    CONSTRUCTOR_ID = 0xc070d93e
    QUALNAME = 'pageBlockPreformatted'
    _PARAMS = (
        ('text', 'text', 'RichText'),
        ('language', 'language', 'string'),
    )

    def __init__(self, text: 'TLObject', language: str):
        self.text = text
        self.language = language


@register
class PageBlockFooter(TLObject):
    """
    TL: pageBlockFooter  (0x48870999)
    Type: PageBlock

    text: RichText
    """
    CONSTRUCTOR_ID = 0x48870999
    QUALNAME = 'pageBlockFooter'
    _PARAMS = (
        ('text', 'text', 'RichText'),
    )

    def __init__(self, text: 'TLObject'):
        self.text = text


@register
class PageBlockDivider(TLObject):
    """
    TL: pageBlockDivider  (0xdb20b188)
    Type: PageBlock
    """
    CONSTRUCTOR_ID = 0xdb20b188
    QUALNAME = 'pageBlockDivider'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class PageBlockAnchor(TLObject):
    """
    TL: pageBlockAnchor  (0xce0d37b0)
    Type: PageBlock

    name: string
    """
    CONSTRUCTOR_ID = 0xce0d37b0
    QUALNAME = 'pageBlockAnchor'
    _PARAMS = (
        ('name', 'name', 'string'),
    )

    def __init__(self, name: str):
        self.name = name


@register
class PageBlockList(TLObject):
    """
    TL: pageBlockList  (0xe4e88011)
    Type: PageBlock

    items: Vector<PageListItem>
    """
    CONSTRUCTOR_ID = 0xe4e88011
    QUALNAME = 'pageBlockList'
    _PARAMS = (
        ('items', 'items', 'Vector<PageListItem>'),
    )

    def __init__(self, items: list):
        self.items = items


@register
class PageBlockBlockquote(TLObject):
    """
    TL: pageBlockBlockquote  (0x263d7c26)
    Type: PageBlock

    text: RichText
    caption: RichText
    """
    CONSTRUCTOR_ID = 0x263d7c26
    QUALNAME = 'pageBlockBlockquote'
    _PARAMS = (
        ('text', 'text', 'RichText'),
        ('caption', 'caption', 'RichText'),
    )

    def __init__(self, text: 'TLObject', caption: 'TLObject'):
        self.text = text
        self.caption = caption


@register
class PageBlockPullquote(TLObject):
    """
    TL: pageBlockPullquote  (0x4f4456d3)
    Type: PageBlock

    text: RichText
    caption: RichText
    """
    CONSTRUCTOR_ID = 0x4f4456d3
    QUALNAME = 'pageBlockPullquote'
    _PARAMS = (
        ('text', 'text', 'RichText'),
        ('caption', 'caption', 'RichText'),
    )

    def __init__(self, text: 'TLObject', caption: 'TLObject'):
        self.text = text
        self.caption = caption


@register
class PageBlockPhoto(TLObject):
    """
    TL: pageBlockPhoto  (0x1759c560)
    Type: PageBlock

    photo_id: long
    caption: PageCaption
    url: flags.0?string
    webpage_id: flags.0?long
    """
    CONSTRUCTOR_ID = 0x1759c560
    QUALNAME = 'pageBlockPhoto'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('photo_id', 'photo_id', 'long'),
        ('caption', 'caption', 'PageCaption'),
        ('url', 'url', 'flags.0?string'),
        ('webpage_id', 'webpage_id', 'flags.0?long'),
    )

    def __init__(self, photo_id: int, caption: 'TLObject', url: str = None, webpage_id: int = None):
        self.photo_id = photo_id
        self.caption = caption
        self.url = url
        self.webpage_id = webpage_id


@register
class PageBlockVideo(TLObject):
    """
    TL: pageBlockVideo  (0x7c8fe7b6)
    Type: PageBlock

    autoplay: flags.0?true
    loop: flags.1?true
    video_id: long
    caption: PageCaption
    """
    CONSTRUCTOR_ID = 0x7c8fe7b6
    QUALNAME = 'pageBlockVideo'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('autoplay', 'autoplay', 'flags.0?true'),
        ('loop', 'loop', 'flags.1?true'),
        ('video_id', 'video_id', 'long'),
        ('caption', 'caption', 'PageCaption'),
    )

    def __init__(self, video_id: int, caption: 'TLObject', autoplay: bool = None, loop: bool = None):
        self.autoplay = autoplay
        self.loop = loop
        self.video_id = video_id
        self.caption = caption


@register
class PageBlockCover(TLObject):
    """
    TL: pageBlockCover  (0x39f23300)
    Type: PageBlock

    cover: PageBlock
    """
    CONSTRUCTOR_ID = 0x39f23300
    QUALNAME = 'pageBlockCover'
    _PARAMS = (
        ('cover', 'cover', 'PageBlock'),
    )

    def __init__(self, cover: 'TLObject'):
        self.cover = cover


@register
class PageBlockEmbed(TLObject):
    """
    TL: pageBlockEmbed  (0xa8718dc5)
    Type: PageBlock

    full_width: flags.0?true
    allow_scrolling: flags.3?true
    url: flags.1?string
    html: flags.2?string
    poster_photo_id: flags.4?long
    w: flags.5?int
    h: flags.5?int
    caption: PageCaption
    """
    CONSTRUCTOR_ID = 0xa8718dc5
    QUALNAME = 'pageBlockEmbed'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('full_width', 'full_width', 'flags.0?true'),
        ('allow_scrolling', 'allow_scrolling', 'flags.3?true'),
        ('url', 'url', 'flags.1?string'),
        ('html', 'html', 'flags.2?string'),
        ('poster_photo_id', 'poster_photo_id', 'flags.4?long'),
        ('w', 'w', 'flags.5?int'),
        ('h', 'h', 'flags.5?int'),
        ('caption', 'caption', 'PageCaption'),
    )

    def __init__(self, caption: 'TLObject', full_width: bool = None, allow_scrolling: bool = None, url: str = None, html: str = None, poster_photo_id: int = None, w: int = None, h: int = None):
        self.full_width = full_width
        self.allow_scrolling = allow_scrolling
        self.url = url
        self.html = html
        self.poster_photo_id = poster_photo_id
        self.w = w
        self.h = h
        self.caption = caption


@register
class PageBlockEmbedPost(TLObject):
    """
    TL: pageBlockEmbedPost  (0xf259a80b)
    Type: PageBlock

    url: string
    webpage_id: long
    author_photo_id: long
    author: string
    date: int
    blocks: Vector<PageBlock>
    caption: PageCaption
    """
    CONSTRUCTOR_ID = 0xf259a80b
    QUALNAME = 'pageBlockEmbedPost'
    _PARAMS = (
        ('url', 'url', 'string'),
        ('webpage_id', 'webpage_id', 'long'),
        ('author_photo_id', 'author_photo_id', 'long'),
        ('author', 'author', 'string'),
        ('date', 'date', 'int'),
        ('blocks', 'blocks', 'Vector<PageBlock>'),
        ('caption', 'caption', 'PageCaption'),
    )

    def __init__(self, url: str, webpage_id: int, author_photo_id: int, author: str, date: int, blocks: list, caption: 'TLObject'):
        self.url = url
        self.webpage_id = webpage_id
        self.author_photo_id = author_photo_id
        self.author = author
        self.date = date
        self.blocks = blocks
        self.caption = caption


@register
class PageBlockCollage(TLObject):
    """
    TL: pageBlockCollage  (0x65a0fa4d)
    Type: PageBlock

    items: Vector<PageBlock>
    caption: PageCaption
    """
    CONSTRUCTOR_ID = 0x65a0fa4d
    QUALNAME = 'pageBlockCollage'
    _PARAMS = (
        ('items', 'items', 'Vector<PageBlock>'),
        ('caption', 'caption', 'PageCaption'),
    )

    def __init__(self, items: list, caption: 'TLObject'):
        self.items = items
        self.caption = caption


@register
class PageBlockSlideshow(TLObject):
    """
    TL: pageBlockSlideshow  (0x031f9590)
    Type: PageBlock

    items: Vector<PageBlock>
    caption: PageCaption
    """
    CONSTRUCTOR_ID = 0x031f9590
    QUALNAME = 'pageBlockSlideshow'
    _PARAMS = (
        ('items', 'items', 'Vector<PageBlock>'),
        ('caption', 'caption', 'PageCaption'),
    )

    def __init__(self, items: list, caption: 'TLObject'):
        self.items = items
        self.caption = caption


@register
class PageBlockChannel(TLObject):
    """
    TL: pageBlockChannel  (0xef1751b5)
    Type: PageBlock

    channel: Chat
    """
    CONSTRUCTOR_ID = 0xef1751b5
    QUALNAME = 'pageBlockChannel'
    _PARAMS = (
        ('channel', 'channel', 'Chat'),
    )

    def __init__(self, channel: 'TLObject'):
        self.channel = channel


@register
class PageBlockAudio(TLObject):
    """
    TL: pageBlockAudio  (0x804361ea)
    Type: PageBlock

    audio_id: long
    caption: PageCaption
    """
    CONSTRUCTOR_ID = 0x804361ea
    QUALNAME = 'pageBlockAudio'
    _PARAMS = (
        ('audio_id', 'audio_id', 'long'),
        ('caption', 'caption', 'PageCaption'),
    )

    def __init__(self, audio_id: int, caption: 'TLObject'):
        self.audio_id = audio_id
        self.caption = caption


@register
class PageBlockKicker(TLObject):
    """
    TL: pageBlockKicker  (0x1e148390)
    Type: PageBlock

    text: RichText
    """
    CONSTRUCTOR_ID = 0x1e148390
    QUALNAME = 'pageBlockKicker'
    _PARAMS = (
        ('text', 'text', 'RichText'),
    )

    def __init__(self, text: 'TLObject'):
        self.text = text


@register
class PageBlockTable(TLObject):
    """
    TL: pageBlockTable  (0xbf4dea82)
    Type: PageBlock

    bordered: flags.0?true
    striped: flags.1?true
    title: RichText
    rows: Vector<PageTableRow>
    """
    CONSTRUCTOR_ID = 0xbf4dea82
    QUALNAME = 'pageBlockTable'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('bordered', 'bordered', 'flags.0?true'),
        ('striped', 'striped', 'flags.1?true'),
        ('title', 'title', 'RichText'),
        ('rows', 'rows', 'Vector<PageTableRow>'),
    )

    def __init__(self, title: 'TLObject', rows: list, bordered: bool = None, striped: bool = None):
        self.bordered = bordered
        self.striped = striped
        self.title = title
        self.rows = rows


@register
class PageBlockOrderedList(TLObject):
    """
    TL: pageBlockOrderedList  (0x9a8ae1e1)
    Type: PageBlock

    items: Vector<PageListOrderedItem>
    """
    CONSTRUCTOR_ID = 0x9a8ae1e1
    QUALNAME = 'pageBlockOrderedList'
    _PARAMS = (
        ('items', 'items', 'Vector<PageListOrderedItem>'),
    )

    def __init__(self, items: list):
        self.items = items


@register
class PageBlockDetails(TLObject):
    """
    TL: pageBlockDetails  (0x76768bed)
    Type: PageBlock

    open: flags.0?true
    blocks: Vector<PageBlock>
    title: RichText
    """
    CONSTRUCTOR_ID = 0x76768bed
    QUALNAME = 'pageBlockDetails'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('open', 'open', 'flags.0?true'),
        ('blocks', 'blocks', 'Vector<PageBlock>'),
        ('title', 'title', 'RichText'),
    )

    def __init__(self, blocks: list, title: 'TLObject', open: bool = None):
        self.open = open
        self.blocks = blocks
        self.title = title


@register
class PageBlockRelatedArticles(TLObject):
    """
    TL: pageBlockRelatedArticles  (0x16115a96)
    Type: PageBlock

    title: RichText
    articles: Vector<PageRelatedArticle>
    """
    CONSTRUCTOR_ID = 0x16115a96
    QUALNAME = 'pageBlockRelatedArticles'
    _PARAMS = (
        ('title', 'title', 'RichText'),
        ('articles', 'articles', 'Vector<PageRelatedArticle>'),
    )

    def __init__(self, title: 'TLObject', articles: list):
        self.title = title
        self.articles = articles


@register
class PageBlockMap(TLObject):
    """
    TL: pageBlockMap  (0xa44f3ef6)
    Type: PageBlock

    geo: GeoPoint
    zoom: int
    w: int
    h: int
    caption: PageCaption
    """
    CONSTRUCTOR_ID = 0xa44f3ef6
    QUALNAME = 'pageBlockMap'
    _PARAMS = (
        ('geo', 'geo', 'GeoPoint'),
        ('zoom', 'zoom', 'int'),
        ('w', 'w', 'int'),
        ('h', 'h', 'int'),
        ('caption', 'caption', 'PageCaption'),
    )

    def __init__(self, geo: 'TLObject', zoom: int, w: int, h: int, caption: 'TLObject'):
        self.geo = geo
        self.zoom = zoom
        self.w = w
        self.h = h
        self.caption = caption


@register
class PhoneCallDiscardReasonMissed(TLObject):
    """
    TL: phoneCallDiscardReasonMissed  (0x85e42301)
    Type: PhoneCallDiscardReason
    """
    CONSTRUCTOR_ID = 0x85e42301
    QUALNAME = 'phoneCallDiscardReasonMissed'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class PhoneCallDiscardReasonDisconnect(TLObject):
    """
    TL: phoneCallDiscardReasonDisconnect  (0xe095c1a0)
    Type: PhoneCallDiscardReason
    """
    CONSTRUCTOR_ID = 0xe095c1a0
    QUALNAME = 'phoneCallDiscardReasonDisconnect'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class PhoneCallDiscardReasonHangup(TLObject):
    """
    TL: phoneCallDiscardReasonHangup  (0x57adc690)
    Type: PhoneCallDiscardReason
    """
    CONSTRUCTOR_ID = 0x57adc690
    QUALNAME = 'phoneCallDiscardReasonHangup'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class PhoneCallDiscardReasonBusy(TLObject):
    """
    TL: phoneCallDiscardReasonBusy  (0xfaf7e8c9)
    Type: PhoneCallDiscardReason
    """
    CONSTRUCTOR_ID = 0xfaf7e8c9
    QUALNAME = 'phoneCallDiscardReasonBusy'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class DataJSON(TLObject):
    """
    TL: dataJSON  (0x7d748d04)
    Type: DataJSON

    data: string
    """
    CONSTRUCTOR_ID = 0x7d748d04
    QUALNAME = 'dataJSON'
    _PARAMS = (
        ('data', 'data', 'string'),
    )

    def __init__(self, data: str):
        self.data = data


@register
class LabeledPrice(TLObject):
    """
    TL: labeledPrice  (0xcb296bf8)
    Type: LabeledPrice

    label: string
    amount: long
    """
    CONSTRUCTOR_ID = 0xcb296bf8
    QUALNAME = 'labeledPrice'
    _PARAMS = (
        ('label', 'label', 'string'),
        ('amount', 'amount', 'long'),
    )

    def __init__(self, label: str, amount: int):
        self.label = label
        self.amount = amount


@register
class Invoice(TLObject):
    """
    TL: invoice  (0x0cd886e0)
    Type: Invoice

    test: flags.0?true
    name_requested: flags.1?true
    phone_requested: flags.2?true
    email_requested: flags.3?true
    shipping_address_requested: flags.4?true
    flexible: flags.5?true
    phone_to_provider: flags.6?true
    email_to_provider: flags.7?true
    currency: string
    prices: Vector<LabeledPrice>
    max_tip_amount: flags.8?long
    suggested_tip_amounts: flags.8?Vector<long>
    """
    CONSTRUCTOR_ID = 0x0cd886e0
    QUALNAME = 'invoice'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('test', 'test', 'flags.0?true'),
        ('name_requested', 'name_requested', 'flags.1?true'),
        ('phone_requested', 'phone_requested', 'flags.2?true'),
        ('email_requested', 'email_requested', 'flags.3?true'),
        ('shipping_address_requested', 'shipping_address_requested', 'flags.4?true'),
        ('flexible', 'flexible', 'flags.5?true'),
        ('phone_to_provider', 'phone_to_provider', 'flags.6?true'),
        ('email_to_provider', 'email_to_provider', 'flags.7?true'),
        ('currency', 'currency', 'string'),
        ('prices', 'prices', 'Vector<LabeledPrice>'),
        ('max_tip_amount', 'max_tip_amount', 'flags.8?long'),
        ('suggested_tip_amounts', 'suggested_tip_amounts', 'flags.8?Vector<long>'),
    )

    def __init__(self, currency: str, prices: list, test: bool = None, name_requested: bool = None, phone_requested: bool = None, email_requested: bool = None, shipping_address_requested: bool = None, flexible: bool = None, phone_to_provider: bool = None, email_to_provider: bool = None, max_tip_amount: int = None, suggested_tip_amounts: list = None):
        self.test = test
        self.name_requested = name_requested
        self.phone_requested = phone_requested
        self.email_requested = email_requested
        self.shipping_address_requested = shipping_address_requested
        self.flexible = flexible
        self.phone_to_provider = phone_to_provider
        self.email_to_provider = email_to_provider
        self.currency = currency
        self.prices = prices
        self.max_tip_amount = max_tip_amount
        self.suggested_tip_amounts = suggested_tip_amounts


@register
class PaymentCharge(TLObject):
    """
    TL: paymentCharge  (0xea02c27e)
    Type: PaymentCharge

    id: string
    provider_charge_id: string
    """
    CONSTRUCTOR_ID = 0xea02c27e
    QUALNAME = 'paymentCharge'
    _PARAMS = (
        ('id', 'id', 'string'),
        ('provider_charge_id', 'provider_charge_id', 'string'),
    )

    def __init__(self, id: str, provider_charge_id: str):
        self.id = id
        self.provider_charge_id = provider_charge_id


@register
class PostAddress(TLObject):
    """
    TL: postAddress  (0x1e8caaeb)
    Type: PostAddress

    street_line1: string
    street_line2: string
    city: string
    state: string
    country_iso2: string
    post_code: string
    """
    CONSTRUCTOR_ID = 0x1e8caaeb
    QUALNAME = 'postAddress'
    _PARAMS = (
        ('street_line1', 'street_line1', 'string'),
        ('street_line2', 'street_line2', 'string'),
        ('city', 'city', 'string'),
        ('state', 'state', 'string'),
        ('country_iso2', 'country_iso2', 'string'),
        ('post_code', 'post_code', 'string'),
    )

    def __init__(self, street_line1: str, street_line2: str, city: str, state: str, country_iso2: str, post_code: str):
        self.street_line1 = street_line1
        self.street_line2 = street_line2
        self.city = city
        self.state = state
        self.country_iso2 = country_iso2
        self.post_code = post_code


@register
class PaymentRequestedInfo(TLObject):
    """
    TL: paymentRequestedInfo  (0x909c3f94)
    Type: PaymentRequestedInfo

    name: flags.0?string
    phone: flags.1?string
    email: flags.2?string
    shipping_address: flags.3?PostAddress
    """
    CONSTRUCTOR_ID = 0x909c3f94
    QUALNAME = 'paymentRequestedInfo'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('name', 'name', 'flags.0?string'),
        ('phone', 'phone', 'flags.1?string'),
        ('email', 'email', 'flags.2?string'),
        ('shipping_address', 'shipping_address', 'flags.3?PostAddress'),
    )

    def __init__(self, name: str = None, phone: str = None, email: str = None, shipping_address: 'TLObject' = None):
        self.name = name
        self.phone = phone
        self.email = email
        self.shipping_address = shipping_address


@register
class PaymentSavedCredentialsCard(TLObject):
    """
    TL: paymentSavedCredentialsCard  (0xcdc27a1f)
    Type: PaymentSavedCredentials

    id: string
    title: string
    """
    CONSTRUCTOR_ID = 0xcdc27a1f
    QUALNAME = 'paymentSavedCredentialsCard'
    _PARAMS = (
        ('id', 'id', 'string'),
        ('title', 'title', 'string'),
    )

    def __init__(self, id: str, title: str):
        self.id = id
        self.title = title


@register
class WebDocument(TLObject):
    """
    TL: webDocument  (0x1c570ed1)
    Type: WebDocument

    url: string
    access_hash: long
    size: int
    mime_type: string
    attributes: Vector<DocumentAttribute>
    """
    CONSTRUCTOR_ID = 0x1c570ed1
    QUALNAME = 'webDocument'
    _PARAMS = (
        ('url', 'url', 'string'),
        ('access_hash', 'access_hash', 'long'),
        ('size', 'size', 'int'),
        ('mime_type', 'mime_type', 'string'),
        ('attributes', 'attributes', 'Vector<DocumentAttribute>'),
    )

    def __init__(self, url: str, access_hash: int, size: int, mime_type: str, attributes: list):
        self.url = url
        self.access_hash = access_hash
        self.size = size
        self.mime_type = mime_type
        self.attributes = attributes


@register
class WebDocumentNoProxy(TLObject):
    """
    TL: webDocumentNoProxy  (0xf9c8bcc6)
    Type: WebDocument

    url: string
    size: int
    mime_type: string
    attributes: Vector<DocumentAttribute>
    """
    CONSTRUCTOR_ID = 0xf9c8bcc6
    QUALNAME = 'webDocumentNoProxy'
    _PARAMS = (
        ('url', 'url', 'string'),
        ('size', 'size', 'int'),
        ('mime_type', 'mime_type', 'string'),
        ('attributes', 'attributes', 'Vector<DocumentAttribute>'),
    )

    def __init__(self, url: str, size: int, mime_type: str, attributes: list):
        self.url = url
        self.size = size
        self.mime_type = mime_type
        self.attributes = attributes


@register
class InputWebDocument(TLObject):
    """
    TL: inputWebDocument  (0x9bed434d)
    Type: InputWebDocument

    url: string
    size: int
    mime_type: string
    attributes: Vector<DocumentAttribute>
    """
    CONSTRUCTOR_ID = 0x9bed434d
    QUALNAME = 'inputWebDocument'
    _PARAMS = (
        ('url', 'url', 'string'),
        ('size', 'size', 'int'),
        ('mime_type', 'mime_type', 'string'),
        ('attributes', 'attributes', 'Vector<DocumentAttribute>'),
    )

    def __init__(self, url: str, size: int, mime_type: str, attributes: list):
        self.url = url
        self.size = size
        self.mime_type = mime_type
        self.attributes = attributes


@register
class InputWebFileLocation(TLObject):
    """
    TL: inputWebFileLocation  (0xc239d686)
    Type: InputWebFileLocation

    url: string
    access_hash: long
    """
    CONSTRUCTOR_ID = 0xc239d686
    QUALNAME = 'inputWebFileLocation'
    _PARAMS = (
        ('url', 'url', 'string'),
        ('access_hash', 'access_hash', 'long'),
    )

    def __init__(self, url: str, access_hash: int):
        self.url = url
        self.access_hash = access_hash


@register
class InputWebFileGeoPointLocation(TLObject):
    """
    TL: inputWebFileGeoPointLocation  (0x9f2221c9)
    Type: InputWebFileLocation

    geo_point: InputGeoPoint
    access_hash: long
    w: int
    h: int
    zoom: int
    scale: int
    """
    CONSTRUCTOR_ID = 0x9f2221c9
    QUALNAME = 'inputWebFileGeoPointLocation'
    _PARAMS = (
        ('geo_point', 'geo_point', 'InputGeoPoint'),
        ('access_hash', 'access_hash', 'long'),
        ('w', 'w', 'int'),
        ('h', 'h', 'int'),
        ('zoom', 'zoom', 'int'),
        ('scale', 'scale', 'int'),
    )

    def __init__(self, geo_point: 'TLObject', access_hash: int, w: int, h: int, zoom: int, scale: int):
        self.geo_point = geo_point
        self.access_hash = access_hash
        self.w = w
        self.h = h
        self.zoom = zoom
        self.scale = scale


@register
class InputPaymentCredentialsSaved(TLObject):
    """
    TL: inputPaymentCredentialsSaved  (0xc10eb2cf)
    Type: InputPaymentCredentials

    id: string
    tmp_password: bytes
    """
    CONSTRUCTOR_ID = 0xc10eb2cf
    QUALNAME = 'inputPaymentCredentialsSaved'
    _PARAMS = (
        ('id', 'id', 'string'),
        ('tmp_password', 'tmp_password', 'bytes'),
    )

    def __init__(self, id: str, tmp_password: bytes):
        self.id = id
        self.tmp_password = tmp_password


@register
class InputPaymentCredentials(TLObject):
    """
    TL: inputPaymentCredentials  (0x3417d728)
    Type: InputPaymentCredentials

    save: flags.0?true
    data: DataJSON
    """
    CONSTRUCTOR_ID = 0x3417d728
    QUALNAME = 'inputPaymentCredentials'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('save', 'save', 'flags.0?true'),
        ('data', 'data', 'DataJSON'),
    )

    def __init__(self, data: 'TLObject', save: bool = None):
        self.save = save
        self.data = data


@register
class InputPaymentCredentialsApplePay(TLObject):
    """
    TL: inputPaymentCredentialsApplePay  (0x0aa1c39f)
    Type: InputPaymentCredentials

    payment_data: DataJSON
    """
    CONSTRUCTOR_ID = 0x0aa1c39f
    QUALNAME = 'inputPaymentCredentialsApplePay'
    _PARAMS = (
        ('payment_data', 'payment_data', 'DataJSON'),
    )

    def __init__(self, payment_data: 'TLObject'):
        self.payment_data = payment_data


@register
class InputPaymentCredentialsGooglePay(TLObject):
    """
    TL: inputPaymentCredentialsGooglePay  (0x8ac32801)
    Type: InputPaymentCredentials

    payment_token: DataJSON
    """
    CONSTRUCTOR_ID = 0x8ac32801
    QUALNAME = 'inputPaymentCredentialsGooglePay'
    _PARAMS = (
        ('payment_token', 'payment_token', 'DataJSON'),
    )

    def __init__(self, payment_token: 'TLObject'):
        self.payment_token = payment_token


@register
class ShippingOption(TLObject):
    """
    TL: shippingOption  (0xb6213cdf)
    Type: ShippingOption

    id: string
    title: string
    prices: Vector<LabeledPrice>
    """
    CONSTRUCTOR_ID = 0xb6213cdf
    QUALNAME = 'shippingOption'
    _PARAMS = (
        ('id', 'id', 'string'),
        ('title', 'title', 'string'),
        ('prices', 'prices', 'Vector<LabeledPrice>'),
    )

    def __init__(self, id: str, title: str, prices: list):
        self.id = id
        self.title = title
        self.prices = prices


@register
class InputStickerSetItem(TLObject):
    """
    TL: inputStickerSetItem  (0xffa0a496)
    Type: InputStickerSetItem

    document: InputDocument
    emoji: string
    mask_coords: flags.0?MaskCoords
    """
    CONSTRUCTOR_ID = 0xffa0a496
    QUALNAME = 'inputStickerSetItem'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('document', 'document', 'InputDocument'),
        ('emoji', 'emoji', 'string'),
        ('mask_coords', 'mask_coords', 'flags.0?MaskCoords'),
    )

    def __init__(self, document: 'TLObject', emoji: str, mask_coords: 'TLObject' = None):
        self.document = document
        self.emoji = emoji
        self.mask_coords = mask_coords


@register
class InputPhoneCall(TLObject):
    """
    TL: inputPhoneCall  (0x1e36fded)
    Type: InputPhoneCall

    id: long
    access_hash: long
    """
    CONSTRUCTOR_ID = 0x1e36fded
    QUALNAME = 'inputPhoneCall'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
    )

    def __init__(self, id: int, access_hash: int):
        self.id = id
        self.access_hash = access_hash


@register
class PhoneCallEmpty(TLObject):
    """
    TL: phoneCallEmpty  (0x5366c915)
    Type: PhoneCall

    id: long
    """
    CONSTRUCTOR_ID = 0x5366c915
    QUALNAME = 'phoneCallEmpty'
    _PARAMS = (
        ('id', 'id', 'long'),
    )

    def __init__(self, id: int):
        self.id = id


@register
class PhoneCallWaiting(TLObject):
    """
    TL: phoneCallWaiting  (0xc5226f17)
    Type: PhoneCall

    video: flags.6?true
    id: long
    access_hash: long
    date: int
    admin_id: long
    participant_id: long
    protocol: PhoneCallProtocol
    receive_date: flags.0?int
    """
    CONSTRUCTOR_ID = 0xc5226f17
    QUALNAME = 'phoneCallWaiting'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('video', 'video', 'flags.6?true'),
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('date', 'date', 'int'),
        ('admin_id', 'admin_id', 'long'),
        ('participant_id', 'participant_id', 'long'),
        ('protocol', 'protocol', 'PhoneCallProtocol'),
        ('receive_date', 'receive_date', 'flags.0?int'),
    )

    def __init__(self, id: int, access_hash: int, date: int, admin_id: int, participant_id: int, protocol: 'TLObject', video: bool = None, receive_date: int = None):
        self.video = video
        self.id = id
        self.access_hash = access_hash
        self.date = date
        self.admin_id = admin_id
        self.participant_id = participant_id
        self.protocol = protocol
        self.receive_date = receive_date


@register
class PhoneCallRequested(TLObject):
    """
    TL: phoneCallRequested  (0x14b0ed0c)
    Type: PhoneCall

    video: flags.6?true
    id: long
    access_hash: long
    date: int
    admin_id: long
    participant_id: long
    g_a_hash: bytes
    protocol: PhoneCallProtocol
    """
    CONSTRUCTOR_ID = 0x14b0ed0c
    QUALNAME = 'phoneCallRequested'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('video', 'video', 'flags.6?true'),
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('date', 'date', 'int'),
        ('admin_id', 'admin_id', 'long'),
        ('participant_id', 'participant_id', 'long'),
        ('g_a_hash', 'g_a_hash', 'bytes'),
        ('protocol', 'protocol', 'PhoneCallProtocol'),
    )

    def __init__(self, id: int, access_hash: int, date: int, admin_id: int, participant_id: int, g_a_hash: bytes, protocol: 'TLObject', video: bool = None):
        self.video = video
        self.id = id
        self.access_hash = access_hash
        self.date = date
        self.admin_id = admin_id
        self.participant_id = participant_id
        self.g_a_hash = g_a_hash
        self.protocol = protocol


@register
class PhoneCallAccepted(TLObject):
    """
    TL: phoneCallAccepted  (0x3660c311)
    Type: PhoneCall

    video: flags.6?true
    id: long
    access_hash: long
    date: int
    admin_id: long
    participant_id: long
    g_b: bytes
    protocol: PhoneCallProtocol
    """
    CONSTRUCTOR_ID = 0x3660c311
    QUALNAME = 'phoneCallAccepted'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('video', 'video', 'flags.6?true'),
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('date', 'date', 'int'),
        ('admin_id', 'admin_id', 'long'),
        ('participant_id', 'participant_id', 'long'),
        ('g_b', 'g_b', 'bytes'),
        ('protocol', 'protocol', 'PhoneCallProtocol'),
    )

    def __init__(self, id: int, access_hash: int, date: int, admin_id: int, participant_id: int, g_b: bytes, protocol: 'TLObject', video: bool = None):
        self.video = video
        self.id = id
        self.access_hash = access_hash
        self.date = date
        self.admin_id = admin_id
        self.participant_id = participant_id
        self.g_b = g_b
        self.protocol = protocol


@register
class PhoneCall(TLObject):
    """
    TL: phoneCall  (0x967f7c67)
    Type: PhoneCall

    p2p_allowed: flags.5?true
    video: flags.6?true
    id: long
    access_hash: long
    date: int
    admin_id: long
    participant_id: long
    g_a_or_b: bytes
    key_fingerprint: long
    protocol: PhoneCallProtocol
    connections: Vector<PhoneConnection>
    start_date: int
    """
    CONSTRUCTOR_ID = 0x967f7c67
    QUALNAME = 'phoneCall'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('p2p_allowed', 'p2p_allowed', 'flags.5?true'),
        ('video', 'video', 'flags.6?true'),
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('date', 'date', 'int'),
        ('admin_id', 'admin_id', 'long'),
        ('participant_id', 'participant_id', 'long'),
        ('g_a_or_b', 'g_a_or_b', 'bytes'),
        ('key_fingerprint', 'key_fingerprint', 'long'),
        ('protocol', 'protocol', 'PhoneCallProtocol'),
        ('connections', 'connections', 'Vector<PhoneConnection>'),
        ('start_date', 'start_date', 'int'),
    )

    def __init__(self, id: int, access_hash: int, date: int, admin_id: int, participant_id: int, g_a_or_b: bytes, key_fingerprint: int, protocol: 'TLObject', connections: list, start_date: int, p2p_allowed: bool = None, video: bool = None):
        self.p2p_allowed = p2p_allowed
        self.video = video
        self.id = id
        self.access_hash = access_hash
        self.date = date
        self.admin_id = admin_id
        self.participant_id = participant_id
        self.g_a_or_b = g_a_or_b
        self.key_fingerprint = key_fingerprint
        self.protocol = protocol
        self.connections = connections
        self.start_date = start_date


@register
class PhoneCallDiscarded(TLObject):
    """
    TL: phoneCallDiscarded  (0x50ca4de1)
    Type: PhoneCall

    need_rating: flags.2?true
    need_debug: flags.3?true
    video: flags.6?true
    id: long
    reason: flags.0?PhoneCallDiscardReason
    duration: flags.1?int
    """
    CONSTRUCTOR_ID = 0x50ca4de1
    QUALNAME = 'phoneCallDiscarded'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('need_rating', 'need_rating', 'flags.2?true'),
        ('need_debug', 'need_debug', 'flags.3?true'),
        ('video', 'video', 'flags.6?true'),
        ('id', 'id', 'long'),
        ('reason', 'reason', 'flags.0?PhoneCallDiscardReason'),
        ('duration', 'duration', 'flags.1?int'),
    )

    def __init__(self, id: int, need_rating: bool = None, need_debug: bool = None, video: bool = None, reason: 'TLObject' = None, duration: int = None):
        self.need_rating = need_rating
        self.need_debug = need_debug
        self.video = video
        self.id = id
        self.reason = reason
        self.duration = duration


@register
class PhoneConnection(TLObject):
    """
    TL: phoneConnection  (0x9d4c17c0)
    Type: PhoneConnection

    id: long
    ip: string
    ipv6: string
    port: int
    peer_tag: bytes
    """
    CONSTRUCTOR_ID = 0x9d4c17c0
    QUALNAME = 'phoneConnection'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('ip', 'ip', 'string'),
        ('ipv6', 'ipv6', 'string'),
        ('port', 'port', 'int'),
        ('peer_tag', 'peer_tag', 'bytes'),
    )

    def __init__(self, id: int, ip: str, ipv6: str, port: int, peer_tag: bytes):
        self.id = id
        self.ip = ip
        self.ipv6 = ipv6
        self.port = port
        self.peer_tag = peer_tag


@register
class PhoneConnectionWebrtc(TLObject):
    """
    TL: phoneConnectionWebrtc  (0x635fe375)
    Type: PhoneConnection

    turn: flags.0?true
    stun: flags.1?true
    id: long
    ip: string
    ipv6: string
    port: int
    username: string
    password: string
    """
    CONSTRUCTOR_ID = 0x635fe375
    QUALNAME = 'phoneConnectionWebrtc'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('turn', 'turn', 'flags.0?true'),
        ('stun', 'stun', 'flags.1?true'),
        ('id', 'id', 'long'),
        ('ip', 'ip', 'string'),
        ('ipv6', 'ipv6', 'string'),
        ('port', 'port', 'int'),
        ('username', 'username', 'string'),
        ('password', 'password', 'string'),
    )

    def __init__(self, id: int, ip: str, ipv6: str, port: int, username: str, password: str, turn: bool = None, stun: bool = None):
        self.turn = turn
        self.stun = stun
        self.id = id
        self.ip = ip
        self.ipv6 = ipv6
        self.port = port
        self.username = username
        self.password = password


@register
class PhoneCallProtocol(TLObject):
    """
    TL: phoneCallProtocol  (0xfc878fc8)
    Type: PhoneCallProtocol

    udp_p2p: flags.0?true
    udp_reflector: flags.1?true
    min_layer: int
    max_layer: int
    library_versions: Vector<string>
    """
    CONSTRUCTOR_ID = 0xfc878fc8
    QUALNAME = 'phoneCallProtocol'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('udp_p2p', 'udp_p2p', 'flags.0?true'),
        ('udp_reflector', 'udp_reflector', 'flags.1?true'),
        ('min_layer', 'min_layer', 'int'),
        ('max_layer', 'max_layer', 'int'),
        ('library_versions', 'library_versions', 'Vector<string>'),
    )

    def __init__(self, min_layer: int, max_layer: int, library_versions: list, udp_p2p: bool = None, udp_reflector: bool = None):
        self.udp_p2p = udp_p2p
        self.udp_reflector = udp_reflector
        self.min_layer = min_layer
        self.max_layer = max_layer
        self.library_versions = library_versions


@register
class CdnPublicKey(TLObject):
    """
    TL: cdnPublicKey  (0xc982eaba)
    Type: CdnPublicKey

    dc_id: int
    public_key: string
    """
    CONSTRUCTOR_ID = 0xc982eaba
    QUALNAME = 'cdnPublicKey'
    _PARAMS = (
        ('dc_id', 'dc_id', 'int'),
        ('public_key', 'public_key', 'string'),
    )

    def __init__(self, dc_id: int, public_key: str):
        self.dc_id = dc_id
        self.public_key = public_key


@register
class CdnConfig(TLObject):
    """
    TL: cdnConfig  (0x5725e40a)
    Type: CdnConfig

    public_keys: Vector<CdnPublicKey>
    """
    CONSTRUCTOR_ID = 0x5725e40a
    QUALNAME = 'cdnConfig'
    _PARAMS = (
        ('public_keys', 'public_keys', 'Vector<CdnPublicKey>'),
    )

    def __init__(self, public_keys: list):
        self.public_keys = public_keys


@register
class LangPackString(TLObject):
    """
    TL: langPackString  (0xcad181f6)
    Type: LangPackString

    key: string
    value: string
    """
    CONSTRUCTOR_ID = 0xcad181f6
    QUALNAME = 'langPackString'
    _PARAMS = (
        ('key', 'key', 'string'),
        ('value', 'value', 'string'),
    )

    def __init__(self, key: str, value: str):
        self.key = key
        self.value = value


@register
class LangPackStringPluralized(TLObject):
    """
    TL: langPackStringPluralized  (0x6c47ac9f)
    Type: LangPackString

    key: string
    zero_value: flags.0?string
    one_value: flags.1?string
    two_value: flags.2?string
    few_value: flags.3?string
    many_value: flags.4?string
    other_value: string
    """
    CONSTRUCTOR_ID = 0x6c47ac9f
    QUALNAME = 'langPackStringPluralized'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('key', 'key', 'string'),
        ('zero_value', 'zero_value', 'flags.0?string'),
        ('one_value', 'one_value', 'flags.1?string'),
        ('two_value', 'two_value', 'flags.2?string'),
        ('few_value', 'few_value', 'flags.3?string'),
        ('many_value', 'many_value', 'flags.4?string'),
        ('other_value', 'other_value', 'string'),
    )

    def __init__(self, key: str, other_value: str, zero_value: str = None, one_value: str = None, two_value: str = None, few_value: str = None, many_value: str = None):
        self.key = key
        self.zero_value = zero_value
        self.one_value = one_value
        self.two_value = two_value
        self.few_value = few_value
        self.many_value = many_value
        self.other_value = other_value


@register
class LangPackStringDeleted(TLObject):
    """
    TL: langPackStringDeleted  (0x2979eeb2)
    Type: LangPackString

    key: string
    """
    CONSTRUCTOR_ID = 0x2979eeb2
    QUALNAME = 'langPackStringDeleted'
    _PARAMS = (
        ('key', 'key', 'string'),
    )

    def __init__(self, key: str):
        self.key = key


@register
class LangPackDifference(TLObject):
    """
    TL: langPackDifference  (0xf385c1f6)
    Type: LangPackDifference

    lang_code: string
    from_version: int
    version: int
    strings: Vector<LangPackString>
    """
    CONSTRUCTOR_ID = 0xf385c1f6
    QUALNAME = 'langPackDifference'
    _PARAMS = (
        ('lang_code', 'lang_code', 'string'),
        ('from_version', 'from_version', 'int'),
        ('version', 'version', 'int'),
        ('strings', 'strings', 'Vector<LangPackString>'),
    )

    def __init__(self, lang_code: str, from_version: int, version: int, strings: list):
        self.lang_code = lang_code
        self.from_version = from_version
        self.version = version
        self.strings = strings


@register
class LangPackLanguage(TLObject):
    """
    TL: langPackLanguage  (0xeeca5ce3)
    Type: LangPackLanguage

    official: flags.0?true
    rtl: flags.2?true
    beta: flags.3?true
    name: string
    native_name: string
    lang_code: string
    base_lang_code: flags.1?string
    plural_code: string
    strings_count: int
    translated_count: int
    translations_url: string
    """
    CONSTRUCTOR_ID = 0xeeca5ce3
    QUALNAME = 'langPackLanguage'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('official', 'official', 'flags.0?true'),
        ('rtl', 'rtl', 'flags.2?true'),
        ('beta', 'beta', 'flags.3?true'),
        ('name', 'name', 'string'),
        ('native_name', 'native_name', 'string'),
        ('lang_code', 'lang_code', 'string'),
        ('base_lang_code', 'base_lang_code', 'flags.1?string'),
        ('plural_code', 'plural_code', 'string'),
        ('strings_count', 'strings_count', 'int'),
        ('translated_count', 'translated_count', 'int'),
        ('translations_url', 'translations_url', 'string'),
    )

    def __init__(self, name: str, native_name: str, lang_code: str, plural_code: str, strings_count: int, translated_count: int, translations_url: str, official: bool = None, rtl: bool = None, beta: bool = None, base_lang_code: str = None):
        self.official = official
        self.rtl = rtl
        self.beta = beta
        self.name = name
        self.native_name = native_name
        self.lang_code = lang_code
        self.base_lang_code = base_lang_code
        self.plural_code = plural_code
        self.strings_count = strings_count
        self.translated_count = translated_count
        self.translations_url = translations_url


@register
class ChannelAdminLogEventActionChangeTitle(TLObject):
    """
    TL: channelAdminLogEventActionChangeTitle  (0xe6dfb825)
    Type: ChannelAdminLogEventAction

    prev_value: string
    new_value: string
    """
    CONSTRUCTOR_ID = 0xe6dfb825
    QUALNAME = 'channelAdminLogEventActionChangeTitle'
    _PARAMS = (
        ('prev_value', 'prev_value', 'string'),
        ('new_value', 'new_value', 'string'),
    )

    def __init__(self, prev_value: str, new_value: str):
        self.prev_value = prev_value
        self.new_value = new_value


@register
class ChannelAdminLogEventActionChangeAbout(TLObject):
    """
    TL: channelAdminLogEventActionChangeAbout  (0x55188a2e)
    Type: ChannelAdminLogEventAction

    prev_value: string
    new_value: string
    """
    CONSTRUCTOR_ID = 0x55188a2e
    QUALNAME = 'channelAdminLogEventActionChangeAbout'
    _PARAMS = (
        ('prev_value', 'prev_value', 'string'),
        ('new_value', 'new_value', 'string'),
    )

    def __init__(self, prev_value: str, new_value: str):
        self.prev_value = prev_value
        self.new_value = new_value


@register
class ChannelAdminLogEventActionChangeUsername(TLObject):
    """
    TL: channelAdminLogEventActionChangeUsername  (0x6a4afc38)
    Type: ChannelAdminLogEventAction

    prev_value: string
    new_value: string
    """
    CONSTRUCTOR_ID = 0x6a4afc38
    QUALNAME = 'channelAdminLogEventActionChangeUsername'
    _PARAMS = (
        ('prev_value', 'prev_value', 'string'),
        ('new_value', 'new_value', 'string'),
    )

    def __init__(self, prev_value: str, new_value: str):
        self.prev_value = prev_value
        self.new_value = new_value


@register
class ChannelAdminLogEventActionChangePhoto(TLObject):
    """
    TL: channelAdminLogEventActionChangePhoto  (0x434bd2af)
    Type: ChannelAdminLogEventAction

    prev_photo: Photo
    new_photo: Photo
    """
    CONSTRUCTOR_ID = 0x434bd2af
    QUALNAME = 'channelAdminLogEventActionChangePhoto'
    _PARAMS = (
        ('prev_photo', 'prev_photo', 'Photo'),
        ('new_photo', 'new_photo', 'Photo'),
    )

    def __init__(self, prev_photo: 'TLObject', new_photo: 'TLObject'):
        self.prev_photo = prev_photo
        self.new_photo = new_photo


@register
class ChannelAdminLogEventActionToggleInvites(TLObject):
    """
    TL: channelAdminLogEventActionToggleInvites  (0x1b7907ae)
    Type: ChannelAdminLogEventAction

    new_value: Bool
    """
    CONSTRUCTOR_ID = 0x1b7907ae
    QUALNAME = 'channelAdminLogEventActionToggleInvites'
    _PARAMS = (
        ('new_value', 'new_value', 'Bool'),
    )

    def __init__(self, new_value: bool):
        self.new_value = new_value


@register
class ChannelAdminLogEventActionToggleSignatures(TLObject):
    """
    TL: channelAdminLogEventActionToggleSignatures  (0x26ae0971)
    Type: ChannelAdminLogEventAction

    new_value: Bool
    """
    CONSTRUCTOR_ID = 0x26ae0971
    QUALNAME = 'channelAdminLogEventActionToggleSignatures'
    _PARAMS = (
        ('new_value', 'new_value', 'Bool'),
    )

    def __init__(self, new_value: bool):
        self.new_value = new_value


@register
class ChannelAdminLogEventActionUpdatePinned(TLObject):
    """
    TL: channelAdminLogEventActionUpdatePinned  (0xe9e82c18)
    Type: ChannelAdminLogEventAction

    message: Message
    """
    CONSTRUCTOR_ID = 0xe9e82c18
    QUALNAME = 'channelAdminLogEventActionUpdatePinned'
    _PARAMS = (
        ('message', 'message', 'Message'),
    )

    def __init__(self, message: 'TLObject'):
        self.message = message


@register
class ChannelAdminLogEventActionEditMessage(TLObject):
    """
    TL: channelAdminLogEventActionEditMessage  (0x709b2405)
    Type: ChannelAdminLogEventAction

    prev_message: Message
    new_message: Message
    """
    CONSTRUCTOR_ID = 0x709b2405
    QUALNAME = 'channelAdminLogEventActionEditMessage'
    _PARAMS = (
        ('prev_message', 'prev_message', 'Message'),
        ('new_message', 'new_message', 'Message'),
    )

    def __init__(self, prev_message: 'TLObject', new_message: 'TLObject'):
        self.prev_message = prev_message
        self.new_message = new_message


@register
class ChannelAdminLogEventActionDeleteMessage(TLObject):
    """
    TL: channelAdminLogEventActionDeleteMessage  (0x42e047bb)
    Type: ChannelAdminLogEventAction

    message: Message
    """
    CONSTRUCTOR_ID = 0x42e047bb
    QUALNAME = 'channelAdminLogEventActionDeleteMessage'
    _PARAMS = (
        ('message', 'message', 'Message'),
    )

    def __init__(self, message: 'TLObject'):
        self.message = message


@register
class ChannelAdminLogEventActionParticipantJoin(TLObject):
    """
    TL: channelAdminLogEventActionParticipantJoin  (0x183040d3)
    Type: ChannelAdminLogEventAction
    """
    CONSTRUCTOR_ID = 0x183040d3
    QUALNAME = 'channelAdminLogEventActionParticipantJoin'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class ChannelAdminLogEventActionParticipantLeave(TLObject):
    """
    TL: channelAdminLogEventActionParticipantLeave  (0xf89777f2)
    Type: ChannelAdminLogEventAction
    """
    CONSTRUCTOR_ID = 0xf89777f2
    QUALNAME = 'channelAdminLogEventActionParticipantLeave'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class ChannelAdminLogEventActionParticipantInvite(TLObject):
    """
    TL: channelAdminLogEventActionParticipantInvite  (0xe31c34d8)
    Type: ChannelAdminLogEventAction

    participant: ChannelParticipant
    """
    CONSTRUCTOR_ID = 0xe31c34d8
    QUALNAME = 'channelAdminLogEventActionParticipantInvite'
    _PARAMS = (
        ('participant', 'participant', 'ChannelParticipant'),
    )

    def __init__(self, participant: 'TLObject'):
        self.participant = participant


@register
class ChannelAdminLogEventActionParticipantToggleBan(TLObject):
    """
    TL: channelAdminLogEventActionParticipantToggleBan  (0xe6d83d7e)
    Type: ChannelAdminLogEventAction

    prev_participant: ChannelParticipant
    new_participant: ChannelParticipant
    """
    CONSTRUCTOR_ID = 0xe6d83d7e
    QUALNAME = 'channelAdminLogEventActionParticipantToggleBan'
    _PARAMS = (
        ('prev_participant', 'prev_participant', 'ChannelParticipant'),
        ('new_participant', 'new_participant', 'ChannelParticipant'),
    )

    def __init__(self, prev_participant: 'TLObject', new_participant: 'TLObject'):
        self.prev_participant = prev_participant
        self.new_participant = new_participant


@register
class ChannelAdminLogEventActionParticipantToggleAdmin(TLObject):
    """
    TL: channelAdminLogEventActionParticipantToggleAdmin  (0xd5676710)
    Type: ChannelAdminLogEventAction

    prev_participant: ChannelParticipant
    new_participant: ChannelParticipant
    """
    CONSTRUCTOR_ID = 0xd5676710
    QUALNAME = 'channelAdminLogEventActionParticipantToggleAdmin'
    _PARAMS = (
        ('prev_participant', 'prev_participant', 'ChannelParticipant'),
        ('new_participant', 'new_participant', 'ChannelParticipant'),
    )

    def __init__(self, prev_participant: 'TLObject', new_participant: 'TLObject'):
        self.prev_participant = prev_participant
        self.new_participant = new_participant


@register
class ChannelAdminLogEventActionChangeStickerSet(TLObject):
    """
    TL: channelAdminLogEventActionChangeStickerSet  (0xb1c3caa7)
    Type: ChannelAdminLogEventAction

    prev_stickerset: InputStickerSet
    new_stickerset: InputStickerSet
    """
    CONSTRUCTOR_ID = 0xb1c3caa7
    QUALNAME = 'channelAdminLogEventActionChangeStickerSet'
    _PARAMS = (
        ('prev_stickerset', 'prev_stickerset', 'InputStickerSet'),
        ('new_stickerset', 'new_stickerset', 'InputStickerSet'),
    )

    def __init__(self, prev_stickerset: 'TLObject', new_stickerset: 'TLObject'):
        self.prev_stickerset = prev_stickerset
        self.new_stickerset = new_stickerset


@register
class ChannelAdminLogEventActionTogglePreHistoryHidden(TLObject):
    """
    TL: channelAdminLogEventActionTogglePreHistoryHidden  (0x5f5c95f1)
    Type: ChannelAdminLogEventAction

    new_value: Bool
    """
    CONSTRUCTOR_ID = 0x5f5c95f1
    QUALNAME = 'channelAdminLogEventActionTogglePreHistoryHidden'
    _PARAMS = (
        ('new_value', 'new_value', 'Bool'),
    )

    def __init__(self, new_value: bool):
        self.new_value = new_value


@register
class ChannelAdminLogEventActionDefaultBannedRights(TLObject):
    """
    TL: channelAdminLogEventActionDefaultBannedRights  (0x2df5fc0a)
    Type: ChannelAdminLogEventAction

    prev_banned_rights: ChatBannedRights
    new_banned_rights: ChatBannedRights
    """
    CONSTRUCTOR_ID = 0x2df5fc0a
    QUALNAME = 'channelAdminLogEventActionDefaultBannedRights'
    _PARAMS = (
        ('prev_banned_rights', 'prev_banned_rights', 'ChatBannedRights'),
        ('new_banned_rights', 'new_banned_rights', 'ChatBannedRights'),
    )

    def __init__(self, prev_banned_rights: 'TLObject', new_banned_rights: 'TLObject'):
        self.prev_banned_rights = prev_banned_rights
        self.new_banned_rights = new_banned_rights


@register
class ChannelAdminLogEventActionStopPoll(TLObject):
    """
    TL: channelAdminLogEventActionStopPoll  (0x8f079643)
    Type: ChannelAdminLogEventAction

    message: Message
    """
    CONSTRUCTOR_ID = 0x8f079643
    QUALNAME = 'channelAdminLogEventActionStopPoll'
    _PARAMS = (
        ('message', 'message', 'Message'),
    )

    def __init__(self, message: 'TLObject'):
        self.message = message


@register
class ChannelAdminLogEventActionChangeLinkedChat(TLObject):
    """
    TL: channelAdminLogEventActionChangeLinkedChat  (0x050c7ac8)
    Type: ChannelAdminLogEventAction

    prev_value: long
    new_value: long
    """
    CONSTRUCTOR_ID = 0x050c7ac8
    QUALNAME = 'channelAdminLogEventActionChangeLinkedChat'
    _PARAMS = (
        ('prev_value', 'prev_value', 'long'),
        ('new_value', 'new_value', 'long'),
    )

    def __init__(self, prev_value: int, new_value: int):
        self.prev_value = prev_value
        self.new_value = new_value


@register
class ChannelAdminLogEventActionChangeLocation(TLObject):
    """
    TL: channelAdminLogEventActionChangeLocation  (0x0e6b76ae)
    Type: ChannelAdminLogEventAction

    prev_value: ChannelLocation
    new_value: ChannelLocation
    """
    CONSTRUCTOR_ID = 0x0e6b76ae
    QUALNAME = 'channelAdminLogEventActionChangeLocation'
    _PARAMS = (
        ('prev_value', 'prev_value', 'ChannelLocation'),
        ('new_value', 'new_value', 'ChannelLocation'),
    )

    def __init__(self, prev_value: 'TLObject', new_value: 'TLObject'):
        self.prev_value = prev_value
        self.new_value = new_value


@register
class ChannelAdminLogEventActionToggleSlowMode(TLObject):
    """
    TL: channelAdminLogEventActionToggleSlowMode  (0x53909779)
    Type: ChannelAdminLogEventAction

    prev_value: int
    new_value: int
    """
    CONSTRUCTOR_ID = 0x53909779
    QUALNAME = 'channelAdminLogEventActionToggleSlowMode'
    _PARAMS = (
        ('prev_value', 'prev_value', 'int'),
        ('new_value', 'new_value', 'int'),
    )

    def __init__(self, prev_value: int, new_value: int):
        self.prev_value = prev_value
        self.new_value = new_value


@register
class ChannelAdminLogEventActionStartGroupCall(TLObject):
    """
    TL: channelAdminLogEventActionStartGroupCall  (0x23209745)
    Type: ChannelAdminLogEventAction

    call: InputGroupCall
    """
    CONSTRUCTOR_ID = 0x23209745
    QUALNAME = 'channelAdminLogEventActionStartGroupCall'
    _PARAMS = (
        ('call', 'call', 'InputGroupCall'),
    )

    def __init__(self, call: 'TLObject'):
        self.call = call


@register
class ChannelAdminLogEventActionDiscardGroupCall(TLObject):
    """
    TL: channelAdminLogEventActionDiscardGroupCall  (0xdb9f9140)
    Type: ChannelAdminLogEventAction

    call: InputGroupCall
    """
    CONSTRUCTOR_ID = 0xdb9f9140
    QUALNAME = 'channelAdminLogEventActionDiscardGroupCall'
    _PARAMS = (
        ('call', 'call', 'InputGroupCall'),
    )

    def __init__(self, call: 'TLObject'):
        self.call = call


@register
class ChannelAdminLogEventActionParticipantMute(TLObject):
    """
    TL: channelAdminLogEventActionParticipantMute  (0xf92424d2)
    Type: ChannelAdminLogEventAction

    participant: GroupCallParticipant
    """
    CONSTRUCTOR_ID = 0xf92424d2
    QUALNAME = 'channelAdminLogEventActionParticipantMute'
    _PARAMS = (
        ('participant', 'participant', 'GroupCallParticipant'),
    )

    def __init__(self, participant: 'TLObject'):
        self.participant = participant


@register
class ChannelAdminLogEventActionParticipantUnmute(TLObject):
    """
    TL: channelAdminLogEventActionParticipantUnmute  (0xe64429c0)
    Type: ChannelAdminLogEventAction

    participant: GroupCallParticipant
    """
    CONSTRUCTOR_ID = 0xe64429c0
    QUALNAME = 'channelAdminLogEventActionParticipantUnmute'
    _PARAMS = (
        ('participant', 'participant', 'GroupCallParticipant'),
    )

    def __init__(self, participant: 'TLObject'):
        self.participant = participant


@register
class ChannelAdminLogEventActionToggleGroupCallSetting(TLObject):
    """
    TL: channelAdminLogEventActionToggleGroupCallSetting  (0x56d6a247)
    Type: ChannelAdminLogEventAction

    join_muted: Bool
    """
    CONSTRUCTOR_ID = 0x56d6a247
    QUALNAME = 'channelAdminLogEventActionToggleGroupCallSetting'
    _PARAMS = (
        ('join_muted', 'join_muted', 'Bool'),
    )

    def __init__(self, join_muted: bool):
        self.join_muted = join_muted


@register
class ChannelAdminLogEventActionParticipantJoinByInvite(TLObject):
    """
    TL: channelAdminLogEventActionParticipantJoinByInvite  (0x5cdada77)
    Type: ChannelAdminLogEventAction

    invite: ExportedChatInvite
    """
    CONSTRUCTOR_ID = 0x5cdada77
    QUALNAME = 'channelAdminLogEventActionParticipantJoinByInvite'
    _PARAMS = (
        ('invite', 'invite', 'ExportedChatInvite'),
    )

    def __init__(self, invite: 'TLObject'):
        self.invite = invite


@register
class ChannelAdminLogEventActionExportedInviteDelete(TLObject):
    """
    TL: channelAdminLogEventActionExportedInviteDelete  (0x5a50fca4)
    Type: ChannelAdminLogEventAction

    invite: ExportedChatInvite
    """
    CONSTRUCTOR_ID = 0x5a50fca4
    QUALNAME = 'channelAdminLogEventActionExportedInviteDelete'
    _PARAMS = (
        ('invite', 'invite', 'ExportedChatInvite'),
    )

    def __init__(self, invite: 'TLObject'):
        self.invite = invite


@register
class ChannelAdminLogEventActionExportedInviteRevoke(TLObject):
    """
    TL: channelAdminLogEventActionExportedInviteRevoke  (0x410a134e)
    Type: ChannelAdminLogEventAction

    invite: ExportedChatInvite
    """
    CONSTRUCTOR_ID = 0x410a134e
    QUALNAME = 'channelAdminLogEventActionExportedInviteRevoke'
    _PARAMS = (
        ('invite', 'invite', 'ExportedChatInvite'),
    )

    def __init__(self, invite: 'TLObject'):
        self.invite = invite


@register
class ChannelAdminLogEventActionExportedInviteEdit(TLObject):
    """
    TL: channelAdminLogEventActionExportedInviteEdit  (0xe90ebb59)
    Type: ChannelAdminLogEventAction

    prev_invite: ExportedChatInvite
    new_invite: ExportedChatInvite
    """
    CONSTRUCTOR_ID = 0xe90ebb59
    QUALNAME = 'channelAdminLogEventActionExportedInviteEdit'
    _PARAMS = (
        ('prev_invite', 'prev_invite', 'ExportedChatInvite'),
        ('new_invite', 'new_invite', 'ExportedChatInvite'),
    )

    def __init__(self, prev_invite: 'TLObject', new_invite: 'TLObject'):
        self.prev_invite = prev_invite
        self.new_invite = new_invite


@register
class ChannelAdminLogEventActionParticipantVolume(TLObject):
    """
    TL: channelAdminLogEventActionParticipantVolume  (0x3e7f6847)
    Type: ChannelAdminLogEventAction

    participant: GroupCallParticipant
    """
    CONSTRUCTOR_ID = 0x3e7f6847
    QUALNAME = 'channelAdminLogEventActionParticipantVolume'
    _PARAMS = (
        ('participant', 'participant', 'GroupCallParticipant'),
    )

    def __init__(self, participant: 'TLObject'):
        self.participant = participant


@register
class ChannelAdminLogEventActionChangeHistoryTTL(TLObject):
    """
    TL: channelAdminLogEventActionChangeHistoryTTL  (0x6e941a38)
    Type: ChannelAdminLogEventAction

    prev_value: int
    new_value: int
    """
    CONSTRUCTOR_ID = 0x6e941a38
    QUALNAME = 'channelAdminLogEventActionChangeHistoryTTL'
    _PARAMS = (
        ('prev_value', 'prev_value', 'int'),
        ('new_value', 'new_value', 'int'),
    )

    def __init__(self, prev_value: int, new_value: int):
        self.prev_value = prev_value
        self.new_value = new_value


@register
class ChannelAdminLogEventActionChangeTheme(TLObject):
    """
    TL: channelAdminLogEventActionChangeTheme  (0xfe69018d)
    Type: ChannelAdminLogEventAction

    prev_value: string
    new_value: string
    """
    CONSTRUCTOR_ID = 0xfe69018d
    QUALNAME = 'channelAdminLogEventActionChangeTheme'
    _PARAMS = (
        ('prev_value', 'prev_value', 'string'),
        ('new_value', 'new_value', 'string'),
    )

    def __init__(self, prev_value: str, new_value: str):
        self.prev_value = prev_value
        self.new_value = new_value


@register
class ChannelAdminLogEvent(TLObject):
    """
    TL: channelAdminLogEvent  (0x1fad68cd)
    Type: ChannelAdminLogEvent

    id: long
    date: int
    user_id: long
    action: ChannelAdminLogEventAction
    """
    CONSTRUCTOR_ID = 0x1fad68cd
    QUALNAME = 'channelAdminLogEvent'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('date', 'date', 'int'),
        ('user_id', 'user_id', 'long'),
        ('action', 'action', 'ChannelAdminLogEventAction'),
    )

    def __init__(self, id: int, date: int, user_id: int, action: 'TLObject'):
        self.id = id
        self.date = date
        self.user_id = user_id
        self.action = action


@register
class ChannelAdminLogEventsFilter(TLObject):
    """
    TL: channelAdminLogEventsFilter  (0xea107ae4)
    Type: ChannelAdminLogEventsFilter

    join: flags.0?true
    leave: flags.1?true
    invite: flags.2?true
    ban: flags.3?true
    unban: flags.4?true
    kick: flags.5?true
    unkick: flags.6?true
    promote: flags.7?true
    demote: flags.8?true
    info: flags.9?true
    settings: flags.10?true
    pinned: flags.11?true
    edit: flags.12?true
    delete: flags.13?true
    group_call: flags.14?true
    invites: flags.15?true
    """
    CONSTRUCTOR_ID = 0xea107ae4
    QUALNAME = 'channelAdminLogEventsFilter'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('join', 'join', 'flags.0?true'),
        ('leave', 'leave', 'flags.1?true'),
        ('invite', 'invite', 'flags.2?true'),
        ('ban', 'ban', 'flags.3?true'),
        ('unban', 'unban', 'flags.4?true'),
        ('kick', 'kick', 'flags.5?true'),
        ('unkick', 'unkick', 'flags.6?true'),
        ('promote', 'promote', 'flags.7?true'),
        ('demote', 'demote', 'flags.8?true'),
        ('info', 'info', 'flags.9?true'),
        ('settings', 'settings', 'flags.10?true'),
        ('pinned', 'pinned', 'flags.11?true'),
        ('edit', 'edit', 'flags.12?true'),
        ('delete', 'delete', 'flags.13?true'),
        ('group_call', 'group_call', 'flags.14?true'),
        ('invites', 'invites', 'flags.15?true'),
    )

    def __init__(self, join: bool = None, leave: bool = None, invite: bool = None, ban: bool = None, unban: bool = None, kick: bool = None, unkick: bool = None, promote: bool = None, demote: bool = None, info: bool = None, settings: bool = None, pinned: bool = None, edit: bool = None, delete: bool = None, group_call: bool = None, invites: bool = None):
        self.join = join
        self.leave = leave
        self.invite = invite
        self.ban = ban
        self.unban = unban
        self.kick = kick
        self.unkick = unkick
        self.promote = promote
        self.demote = demote
        self.info = info
        self.settings = settings
        self.pinned = pinned
        self.edit = edit
        self.delete = delete
        self.group_call = group_call
        self.invites = invites


@register
class PopularContact(TLObject):
    """
    TL: popularContact  (0x5ce14175)
    Type: PopularContact

    client_id: long
    importers: int
    """
    CONSTRUCTOR_ID = 0x5ce14175
    QUALNAME = 'popularContact'
    _PARAMS = (
        ('client_id', 'client_id', 'long'),
        ('importers', 'importers', 'int'),
    )

    def __init__(self, client_id: int, importers: int):
        self.client_id = client_id
        self.importers = importers


@register
class RecentMeUrlUnknown(TLObject):
    """
    TL: recentMeUrlUnknown  (0x46e1d13d)
    Type: RecentMeUrl

    url: string
    """
    CONSTRUCTOR_ID = 0x46e1d13d
    QUALNAME = 'recentMeUrlUnknown'
    _PARAMS = (
        ('url', 'url', 'string'),
    )

    def __init__(self, url: str):
        self.url = url


@register
class RecentMeUrlUser(TLObject):
    """
    TL: recentMeUrlUser  (0xb92c09e2)
    Type: RecentMeUrl

    url: string
    user_id: long
    """
    CONSTRUCTOR_ID = 0xb92c09e2
    QUALNAME = 'recentMeUrlUser'
    _PARAMS = (
        ('url', 'url', 'string'),
        ('user_id', 'user_id', 'long'),
    )

    def __init__(self, url: str, user_id: int):
        self.url = url
        self.user_id = user_id


@register
class RecentMeUrlChat(TLObject):
    """
    TL: recentMeUrlChat  (0xb2da71d2)
    Type: RecentMeUrl

    url: string
    chat_id: long
    """
    CONSTRUCTOR_ID = 0xb2da71d2
    QUALNAME = 'recentMeUrlChat'
    _PARAMS = (
        ('url', 'url', 'string'),
        ('chat_id', 'chat_id', 'long'),
    )

    def __init__(self, url: str, chat_id: int):
        self.url = url
        self.chat_id = chat_id


@register
class RecentMeUrlChatInvite(TLObject):
    """
    TL: recentMeUrlChatInvite  (0xeb49081d)
    Type: RecentMeUrl

    url: string
    chat_invite: ChatInvite
    """
    CONSTRUCTOR_ID = 0xeb49081d
    QUALNAME = 'recentMeUrlChatInvite'
    _PARAMS = (
        ('url', 'url', 'string'),
        ('chat_invite', 'chat_invite', 'ChatInvite'),
    )

    def __init__(self, url: str, chat_invite: 'TLObject'):
        self.url = url
        self.chat_invite = chat_invite


@register
class RecentMeUrlStickerSet(TLObject):
    """
    TL: recentMeUrlStickerSet  (0xbc0a57dc)
    Type: RecentMeUrl

    url: string
    set: StickerSetCovered
    """
    CONSTRUCTOR_ID = 0xbc0a57dc
    QUALNAME = 'recentMeUrlStickerSet'
    _PARAMS = (
        ('url', 'url', 'string'),
        ('set', 'set', 'StickerSetCovered'),
    )

    def __init__(self, url: str, set: 'TLObject'):
        self.url = url
        self.set = set


@register
class InputSingleMedia(TLObject):
    """
    TL: inputSingleMedia  (0x1cc6e91f)
    Type: InputSingleMedia

    media: InputMedia
    random_id: long
    message: string
    entities: flags.0?Vector<MessageEntity>
    """
    CONSTRUCTOR_ID = 0x1cc6e91f
    QUALNAME = 'inputSingleMedia'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('media', 'media', 'InputMedia'),
        ('random_id', 'random_id', 'long'),
        ('message', 'message', 'string'),
        ('entities', 'entities', 'flags.0?Vector<MessageEntity>'),
    )

    def __init__(self, media: 'TLObject', random_id: int, message: str, entities: list = None):
        self.media = media
        self.random_id = random_id
        self.message = message
        self.entities = entities


@register
class WebAuthorization(TLObject):
    """
    TL: webAuthorization  (0xa6f8f452)
    Type: WebAuthorization

    hash: long
    bot_id: long
    domain: string
    browser: string
    platform: string
    date_created: int
    date_active: int
    ip: string
    region: string
    """
    CONSTRUCTOR_ID = 0xa6f8f452
    QUALNAME = 'webAuthorization'
    _PARAMS = (
        ('hash', 'hash', 'long'),
        ('bot_id', 'bot_id', 'long'),
        ('domain', 'domain', 'string'),
        ('browser', 'browser', 'string'),
        ('platform', 'platform', 'string'),
        ('date_created', 'date_created', 'int'),
        ('date_active', 'date_active', 'int'),
        ('ip', 'ip', 'string'),
        ('region', 'region', 'string'),
    )

    def __init__(self, hash: int, bot_id: int, domain: str, browser: str, platform: str, date_created: int, date_active: int, ip: str, region: str):
        self.hash = hash
        self.bot_id = bot_id
        self.domain = domain
        self.browser = browser
        self.platform = platform
        self.date_created = date_created
        self.date_active = date_active
        self.ip = ip
        self.region = region


@register
class InputMessageID(TLObject):
    """
    TL: inputMessageID  (0xa676a322)
    Type: InputMessage

    id: int
    """
    CONSTRUCTOR_ID = 0xa676a322
    QUALNAME = 'inputMessageID'
    _PARAMS = (
        ('id', 'id', 'int'),
    )

    def __init__(self, id: int):
        self.id = id


@register
class InputMessageReplyTo(TLObject):
    """
    TL: inputMessageReplyTo  (0xbad88395)
    Type: InputMessage

    id: int
    """
    CONSTRUCTOR_ID = 0xbad88395
    QUALNAME = 'inputMessageReplyTo'
    _PARAMS = (
        ('id', 'id', 'int'),
    )

    def __init__(self, id: int):
        self.id = id


@register
class InputMessagePinned(TLObject):
    """
    TL: inputMessagePinned  (0x86872538)
    Type: InputMessage
    """
    CONSTRUCTOR_ID = 0x86872538
    QUALNAME = 'inputMessagePinned'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputMessageCallbackQuery(TLObject):
    """
    TL: inputMessageCallbackQuery  (0xacfa1a7e)
    Type: InputMessage

    id: int
    query_id: long
    """
    CONSTRUCTOR_ID = 0xacfa1a7e
    QUALNAME = 'inputMessageCallbackQuery'
    _PARAMS = (
        ('id', 'id', 'int'),
        ('query_id', 'query_id', 'long'),
    )

    def __init__(self, id: int, query_id: int):
        self.id = id
        self.query_id = query_id


@register
class InputDialogPeer(TLObject):
    """
    TL: inputDialogPeer  (0xfcaafeb7)
    Type: InputDialogPeer

    peer: InputPeer
    """
    CONSTRUCTOR_ID = 0xfcaafeb7
    QUALNAME = 'inputDialogPeer'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
    )

    def __init__(self, peer: 'TLObject'):
        self.peer = peer


@register
class InputDialogPeerFolder(TLObject):
    """
    TL: inputDialogPeerFolder  (0x64600527)
    Type: InputDialogPeer

    folder_id: int
    """
    CONSTRUCTOR_ID = 0x64600527
    QUALNAME = 'inputDialogPeerFolder'
    _PARAMS = (
        ('folder_id', 'folder_id', 'int'),
    )

    def __init__(self, folder_id: int):
        self.folder_id = folder_id


@register
class DialogPeer(TLObject):
    """
    TL: dialogPeer  (0xe56dbf05)
    Type: DialogPeer

    peer: Peer
    """
    CONSTRUCTOR_ID = 0xe56dbf05
    QUALNAME = 'dialogPeer'
    _PARAMS = (
        ('peer', 'peer', 'Peer'),
    )

    def __init__(self, peer: 'TLObject'):
        self.peer = peer


@register
class DialogPeerFolder(TLObject):
    """
    TL: dialogPeerFolder  (0x514519e2)
    Type: DialogPeer

    folder_id: int
    """
    CONSTRUCTOR_ID = 0x514519e2
    QUALNAME = 'dialogPeerFolder'
    _PARAMS = (
        ('folder_id', 'folder_id', 'int'),
    )

    def __init__(self, folder_id: int):
        self.folder_id = folder_id


@register
class FileHash(TLObject):
    """
    TL: fileHash  (0x6242c773)
    Type: FileHash

    offset: int
    limit: int
    hash: bytes
    """
    CONSTRUCTOR_ID = 0x6242c773
    QUALNAME = 'fileHash'
    _PARAMS = (
        ('offset', 'offset', 'int'),
        ('limit', 'limit', 'int'),
        ('hash', 'hash', 'bytes'),
    )

    def __init__(self, offset: int, limit: int, hash: bytes):
        self.offset = offset
        self.limit = limit
        self.hash = hash


@register
class InputClientProxy(TLObject):
    """
    TL: inputClientProxy  (0x75588b3f)
    Type: InputClientProxy

    address: string
    port: int
    """
    CONSTRUCTOR_ID = 0x75588b3f
    QUALNAME = 'inputClientProxy'
    _PARAMS = (
        ('address', 'address', 'string'),
        ('port', 'port', 'int'),
    )

    def __init__(self, address: str, port: int):
        self.address = address
        self.port = port


@register
class InputSecureFileUploaded(TLObject):
    """
    TL: inputSecureFileUploaded  (0x3334b0f0)
    Type: InputSecureFile

    id: long
    parts: int
    md5_checksum: string
    file_hash: bytes
    secret: bytes
    """
    CONSTRUCTOR_ID = 0x3334b0f0
    QUALNAME = 'inputSecureFileUploaded'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('parts', 'parts', 'int'),
        ('md5_checksum', 'md5_checksum', 'string'),
        ('file_hash', 'file_hash', 'bytes'),
        ('secret', 'secret', 'bytes'),
    )

    def __init__(self, id: int, parts: int, md5_checksum: str, file_hash: bytes, secret: bytes):
        self.id = id
        self.parts = parts
        self.md5_checksum = md5_checksum
        self.file_hash = file_hash
        self.secret = secret


@register
class InputSecureFile(TLObject):
    """
    TL: inputSecureFile  (0x5367e5be)
    Type: InputSecureFile

    id: long
    access_hash: long
    """
    CONSTRUCTOR_ID = 0x5367e5be
    QUALNAME = 'inputSecureFile'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
    )

    def __init__(self, id: int, access_hash: int):
        self.id = id
        self.access_hash = access_hash


@register
class SecureFileEmpty(TLObject):
    """
    TL: secureFileEmpty  (0x64199744)
    Type: SecureFile
    """
    CONSTRUCTOR_ID = 0x64199744
    QUALNAME = 'secureFileEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SecureFile(TLObject):
    """
    TL: secureFile  (0xe0277a62)
    Type: SecureFile

    id: long
    access_hash: long
    size: int
    dc_id: int
    date: int
    file_hash: bytes
    secret: bytes
    """
    CONSTRUCTOR_ID = 0xe0277a62
    QUALNAME = 'secureFile'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('size', 'size', 'int'),
        ('dc_id', 'dc_id', 'int'),
        ('date', 'date', 'int'),
        ('file_hash', 'file_hash', 'bytes'),
        ('secret', 'secret', 'bytes'),
    )

    def __init__(self, id: int, access_hash: int, size: int, dc_id: int, date: int, file_hash: bytes, secret: bytes):
        self.id = id
        self.access_hash = access_hash
        self.size = size
        self.dc_id = dc_id
        self.date = date
        self.file_hash = file_hash
        self.secret = secret


@register
class SecureData(TLObject):
    """
    TL: secureData  (0x8aeabec3)
    Type: SecureData

    data: bytes
    data_hash: bytes
    secret: bytes
    """
    CONSTRUCTOR_ID = 0x8aeabec3
    QUALNAME = 'secureData'
    _PARAMS = (
        ('data', 'data', 'bytes'),
        ('data_hash', 'data_hash', 'bytes'),
        ('secret', 'secret', 'bytes'),
    )

    def __init__(self, data: bytes, data_hash: bytes, secret: bytes):
        self.data = data
        self.data_hash = data_hash
        self.secret = secret


@register
class SecurePlainPhone(TLObject):
    """
    TL: securePlainPhone  (0x7d6099dd)
    Type: SecurePlainData

    phone: string
    """
    CONSTRUCTOR_ID = 0x7d6099dd
    QUALNAME = 'securePlainPhone'
    _PARAMS = (
        ('phone', 'phone', 'string'),
    )

    def __init__(self, phone: str):
        self.phone = phone


@register
class SecurePlainEmail(TLObject):
    """
    TL: securePlainEmail  (0x21ec5a5f)
    Type: SecurePlainData

    email: string
    """
    CONSTRUCTOR_ID = 0x21ec5a5f
    QUALNAME = 'securePlainEmail'
    _PARAMS = (
        ('email', 'email', 'string'),
    )

    def __init__(self, email: str):
        self.email = email


@register
class SecureValueTypePersonalDetails(TLObject):
    """
    TL: secureValueTypePersonalDetails  (0x9d2a81e3)
    Type: SecureValueType
    """
    CONSTRUCTOR_ID = 0x9d2a81e3
    QUALNAME = 'secureValueTypePersonalDetails'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SecureValueTypePassport(TLObject):
    """
    TL: secureValueTypePassport  (0x3dac6a00)
    Type: SecureValueType
    """
    CONSTRUCTOR_ID = 0x3dac6a00
    QUALNAME = 'secureValueTypePassport'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SecureValueTypeDriverLicense(TLObject):
    """
    TL: secureValueTypeDriverLicense  (0x06e425c4)
    Type: SecureValueType
    """
    CONSTRUCTOR_ID = 0x06e425c4
    QUALNAME = 'secureValueTypeDriverLicense'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SecureValueTypeIdentityCard(TLObject):
    """
    TL: secureValueTypeIdentityCard  (0xa0d0744b)
    Type: SecureValueType
    """
    CONSTRUCTOR_ID = 0xa0d0744b
    QUALNAME = 'secureValueTypeIdentityCard'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SecureValueTypeInternalPassport(TLObject):
    """
    TL: secureValueTypeInternalPassport  (0x99a48f23)
    Type: SecureValueType
    """
    CONSTRUCTOR_ID = 0x99a48f23
    QUALNAME = 'secureValueTypeInternalPassport'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SecureValueTypeAddress(TLObject):
    """
    TL: secureValueTypeAddress  (0xcbe31e26)
    Type: SecureValueType
    """
    CONSTRUCTOR_ID = 0xcbe31e26
    QUALNAME = 'secureValueTypeAddress'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SecureValueTypeUtilityBill(TLObject):
    """
    TL: secureValueTypeUtilityBill  (0xfc36954e)
    Type: SecureValueType
    """
    CONSTRUCTOR_ID = 0xfc36954e
    QUALNAME = 'secureValueTypeUtilityBill'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SecureValueTypeBankStatement(TLObject):
    """
    TL: secureValueTypeBankStatement  (0x89137c0d)
    Type: SecureValueType
    """
    CONSTRUCTOR_ID = 0x89137c0d
    QUALNAME = 'secureValueTypeBankStatement'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SecureValueTypeRentalAgreement(TLObject):
    """
    TL: secureValueTypeRentalAgreement  (0x8b883488)
    Type: SecureValueType
    """
    CONSTRUCTOR_ID = 0x8b883488
    QUALNAME = 'secureValueTypeRentalAgreement'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SecureValueTypePassportRegistration(TLObject):
    """
    TL: secureValueTypePassportRegistration  (0x99e3806a)
    Type: SecureValueType
    """
    CONSTRUCTOR_ID = 0x99e3806a
    QUALNAME = 'secureValueTypePassportRegistration'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SecureValueTypeTemporaryRegistration(TLObject):
    """
    TL: secureValueTypeTemporaryRegistration  (0xea02ec33)
    Type: SecureValueType
    """
    CONSTRUCTOR_ID = 0xea02ec33
    QUALNAME = 'secureValueTypeTemporaryRegistration'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SecureValueTypePhone(TLObject):
    """
    TL: secureValueTypePhone  (0xb320aadb)
    Type: SecureValueType
    """
    CONSTRUCTOR_ID = 0xb320aadb
    QUALNAME = 'secureValueTypePhone'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SecureValueTypeEmail(TLObject):
    """
    TL: secureValueTypeEmail  (0x8e3ca7ee)
    Type: SecureValueType
    """
    CONSTRUCTOR_ID = 0x8e3ca7ee
    QUALNAME = 'secureValueTypeEmail'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SecureValue(TLObject):
    """
    TL: secureValue  (0x187fa0ca)
    Type: SecureValue

    type: SecureValueType
    data: flags.0?SecureData
    front_side: flags.1?SecureFile
    reverse_side: flags.2?SecureFile
    selfie: flags.3?SecureFile
    translation: flags.6?Vector<SecureFile>
    files: flags.4?Vector<SecureFile>
    plain_data: flags.5?SecurePlainData
    hash: bytes
    """
    CONSTRUCTOR_ID = 0x187fa0ca
    QUALNAME = 'secureValue'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('type', 'type', 'SecureValueType'),
        ('data', 'data', 'flags.0?SecureData'),
        ('front_side', 'front_side', 'flags.1?SecureFile'),
        ('reverse_side', 'reverse_side', 'flags.2?SecureFile'),
        ('selfie', 'selfie', 'flags.3?SecureFile'),
        ('translation', 'translation', 'flags.6?Vector<SecureFile>'),
        ('files', 'files', 'flags.4?Vector<SecureFile>'),
        ('plain_data', 'plain_data', 'flags.5?SecurePlainData'),
        ('hash', 'hash', 'bytes'),
    )

    def __init__(self, type: 'TLObject', hash: bytes, data: 'TLObject' = None, front_side: 'TLObject' = None, reverse_side: 'TLObject' = None, selfie: 'TLObject' = None, translation: list = None, files: list = None, plain_data: 'TLObject' = None):
        self.type = type
        self.data = data
        self.front_side = front_side
        self.reverse_side = reverse_side
        self.selfie = selfie
        self.translation = translation
        self.files = files
        self.plain_data = plain_data
        self.hash = hash


@register
class InputSecureValue(TLObject):
    """
    TL: inputSecureValue  (0xdb21d0a7)
    Type: InputSecureValue

    type: SecureValueType
    data: flags.0?SecureData
    front_side: flags.1?InputSecureFile
    reverse_side: flags.2?InputSecureFile
    selfie: flags.3?InputSecureFile
    translation: flags.6?Vector<InputSecureFile>
    files: flags.4?Vector<InputSecureFile>
    plain_data: flags.5?SecurePlainData
    """
    CONSTRUCTOR_ID = 0xdb21d0a7
    QUALNAME = 'inputSecureValue'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('type', 'type', 'SecureValueType'),
        ('data', 'data', 'flags.0?SecureData'),
        ('front_side', 'front_side', 'flags.1?InputSecureFile'),
        ('reverse_side', 'reverse_side', 'flags.2?InputSecureFile'),
        ('selfie', 'selfie', 'flags.3?InputSecureFile'),
        ('translation', 'translation', 'flags.6?Vector<InputSecureFile>'),
        ('files', 'files', 'flags.4?Vector<InputSecureFile>'),
        ('plain_data', 'plain_data', 'flags.5?SecurePlainData'),
    )

    def __init__(self, type: 'TLObject', data: 'TLObject' = None, front_side: 'TLObject' = None, reverse_side: 'TLObject' = None, selfie: 'TLObject' = None, translation: list = None, files: list = None, plain_data: 'TLObject' = None):
        self.type = type
        self.data = data
        self.front_side = front_side
        self.reverse_side = reverse_side
        self.selfie = selfie
        self.translation = translation
        self.files = files
        self.plain_data = plain_data


@register
class SecureValueHash(TLObject):
    """
    TL: secureValueHash  (0xed1ecdb0)
    Type: SecureValueHash

    type: SecureValueType
    hash: bytes
    """
    CONSTRUCTOR_ID = 0xed1ecdb0
    QUALNAME = 'secureValueHash'
    _PARAMS = (
        ('type', 'type', 'SecureValueType'),
        ('hash', 'hash', 'bytes'),
    )

    def __init__(self, type: 'TLObject', hash: bytes):
        self.type = type
        self.hash = hash


@register
class SecureValueErrorData(TLObject):
    """
    TL: secureValueErrorData  (0xe8a40bd9)
    Type: SecureValueError

    type: SecureValueType
    data_hash: bytes
    field: string
    text: string
    """
    CONSTRUCTOR_ID = 0xe8a40bd9
    QUALNAME = 'secureValueErrorData'
    _PARAMS = (
        ('type', 'type', 'SecureValueType'),
        ('data_hash', 'data_hash', 'bytes'),
        ('field', 'field', 'string'),
        ('text', 'text', 'string'),
    )

    def __init__(self, type: 'TLObject', data_hash: bytes, field: str, text: str):
        self.type = type
        self.data_hash = data_hash
        self.field = field
        self.text = text


@register
class SecureValueErrorFrontSide(TLObject):
    """
    TL: secureValueErrorFrontSide  (0x00be3dfa)
    Type: SecureValueError

    type: SecureValueType
    file_hash: bytes
    text: string
    """
    CONSTRUCTOR_ID = 0x00be3dfa
    QUALNAME = 'secureValueErrorFrontSide'
    _PARAMS = (
        ('type', 'type', 'SecureValueType'),
        ('file_hash', 'file_hash', 'bytes'),
        ('text', 'text', 'string'),
    )

    def __init__(self, type: 'TLObject', file_hash: bytes, text: str):
        self.type = type
        self.file_hash = file_hash
        self.text = text


@register
class SecureValueErrorReverseSide(TLObject):
    """
    TL: secureValueErrorReverseSide  (0x868a2aa5)
    Type: SecureValueError

    type: SecureValueType
    file_hash: bytes
    text: string
    """
    CONSTRUCTOR_ID = 0x868a2aa5
    QUALNAME = 'secureValueErrorReverseSide'
    _PARAMS = (
        ('type', 'type', 'SecureValueType'),
        ('file_hash', 'file_hash', 'bytes'),
        ('text', 'text', 'string'),
    )

    def __init__(self, type: 'TLObject', file_hash: bytes, text: str):
        self.type = type
        self.file_hash = file_hash
        self.text = text


@register
class SecureValueErrorSelfie(TLObject):
    """
    TL: secureValueErrorSelfie  (0xe537ced6)
    Type: SecureValueError

    type: SecureValueType
    file_hash: bytes
    text: string
    """
    CONSTRUCTOR_ID = 0xe537ced6
    QUALNAME = 'secureValueErrorSelfie'
    _PARAMS = (
        ('type', 'type', 'SecureValueType'),
        ('file_hash', 'file_hash', 'bytes'),
        ('text', 'text', 'string'),
    )

    def __init__(self, type: 'TLObject', file_hash: bytes, text: str):
        self.type = type
        self.file_hash = file_hash
        self.text = text


@register
class SecureValueErrorFile(TLObject):
    """
    TL: secureValueErrorFile  (0x7a700873)
    Type: SecureValueError

    type: SecureValueType
    file_hash: bytes
    text: string
    """
    CONSTRUCTOR_ID = 0x7a700873
    QUALNAME = 'secureValueErrorFile'
    _PARAMS = (
        ('type', 'type', 'SecureValueType'),
        ('file_hash', 'file_hash', 'bytes'),
        ('text', 'text', 'string'),
    )

    def __init__(self, type: 'TLObject', file_hash: bytes, text: str):
        self.type = type
        self.file_hash = file_hash
        self.text = text


@register
class SecureValueErrorFiles(TLObject):
    """
    TL: secureValueErrorFiles  (0x666220e9)
    Type: SecureValueError

    type: SecureValueType
    file_hash: Vector<bytes>
    text: string
    """
    CONSTRUCTOR_ID = 0x666220e9
    QUALNAME = 'secureValueErrorFiles'
    _PARAMS = (
        ('type', 'type', 'SecureValueType'),
        ('file_hash', 'file_hash', 'Vector<bytes>'),
        ('text', 'text', 'string'),
    )

    def __init__(self, type: 'TLObject', file_hash: list, text: str):
        self.type = type
        self.file_hash = file_hash
        self.text = text


@register
class SecureValueError(TLObject):
    """
    TL: secureValueError  (0x869d758f)
    Type: SecureValueError

    type: SecureValueType
    hash: bytes
    text: string
    """
    CONSTRUCTOR_ID = 0x869d758f
    QUALNAME = 'secureValueError'
    _PARAMS = (
        ('type', 'type', 'SecureValueType'),
        ('hash', 'hash', 'bytes'),
        ('text', 'text', 'string'),
    )

    def __init__(self, type: 'TLObject', hash: bytes, text: str):
        self.type = type
        self.hash = hash
        self.text = text


@register
class SecureValueErrorTranslationFile(TLObject):
    """
    TL: secureValueErrorTranslationFile  (0xa1144770)
    Type: SecureValueError

    type: SecureValueType
    file_hash: bytes
    text: string
    """
    CONSTRUCTOR_ID = 0xa1144770
    QUALNAME = 'secureValueErrorTranslationFile'
    _PARAMS = (
        ('type', 'type', 'SecureValueType'),
        ('file_hash', 'file_hash', 'bytes'),
        ('text', 'text', 'string'),
    )

    def __init__(self, type: 'TLObject', file_hash: bytes, text: str):
        self.type = type
        self.file_hash = file_hash
        self.text = text


@register
class SecureValueErrorTranslationFiles(TLObject):
    """
    TL: secureValueErrorTranslationFiles  (0x34636dd8)
    Type: SecureValueError

    type: SecureValueType
    file_hash: Vector<bytes>
    text: string
    """
    CONSTRUCTOR_ID = 0x34636dd8
    QUALNAME = 'secureValueErrorTranslationFiles'
    _PARAMS = (
        ('type', 'type', 'SecureValueType'),
        ('file_hash', 'file_hash', 'Vector<bytes>'),
        ('text', 'text', 'string'),
    )

    def __init__(self, type: 'TLObject', file_hash: list, text: str):
        self.type = type
        self.file_hash = file_hash
        self.text = text


@register
class SecureCredentialsEncrypted(TLObject):
    """
    TL: secureCredentialsEncrypted  (0x33f0ea47)
    Type: SecureCredentialsEncrypted

    data: bytes
    hash: bytes
    secret: bytes
    """
    CONSTRUCTOR_ID = 0x33f0ea47
    QUALNAME = 'secureCredentialsEncrypted'
    _PARAMS = (
        ('data', 'data', 'bytes'),
        ('hash', 'hash', 'bytes'),
        ('secret', 'secret', 'bytes'),
    )

    def __init__(self, data: bytes, hash: bytes, secret: bytes):
        self.data = data
        self.hash = hash
        self.secret = secret


@register
class SavedPhoneContact(TLObject):
    """
    TL: savedPhoneContact  (0x1142bd56)
    Type: SavedContact

    phone: string
    first_name: string
    last_name: string
    date: int
    """
    CONSTRUCTOR_ID = 0x1142bd56
    QUALNAME = 'savedPhoneContact'
    _PARAMS = (
        ('phone', 'phone', 'string'),
        ('first_name', 'first_name', 'string'),
        ('last_name', 'last_name', 'string'),
        ('date', 'date', 'int'),
    )

    def __init__(self, phone: str, first_name: str, last_name: str, date: int):
        self.phone = phone
        self.first_name = first_name
        self.last_name = last_name
        self.date = date


@register
class PasswordKdfAlgoUnknown(TLObject):
    """
    TL: passwordKdfAlgoUnknown  (0xd45ab096)
    Type: PasswordKdfAlgo
    """
    CONSTRUCTOR_ID = 0xd45ab096
    QUALNAME = 'passwordKdfAlgoUnknown'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class PasswordKdfAlgoSHA256SHA256PBKDF2HMACSHA512iter100000SHA256ModPow(TLObject):
    """
    TL: passwordKdfAlgoSHA256SHA256PBKDF2HMACSHA512iter100000SHA256ModPow  (0x3a912d4a)
    Type: PasswordKdfAlgo

    salt1: bytes
    salt2: bytes
    g: int
    p: bytes
    """
    CONSTRUCTOR_ID = 0x3a912d4a
    QUALNAME = 'passwordKdfAlgoSHA256SHA256PBKDF2HMACSHA512iter100000SHA256ModPow'
    _PARAMS = (
        ('salt1', 'salt1', 'bytes'),
        ('salt2', 'salt2', 'bytes'),
        ('g', 'g', 'int'),
        ('p', 'p', 'bytes'),
    )

    def __init__(self, salt1: bytes, salt2: bytes, g: int, p: bytes):
        self.salt1 = salt1
        self.salt2 = salt2
        self.g = g
        self.p = p


@register
class SecurePasswordKdfAlgoUnknown(TLObject):
    """
    TL: securePasswordKdfAlgoUnknown  (0x004a8537)
    Type: SecurePasswordKdfAlgo
    """
    CONSTRUCTOR_ID = 0x004a8537
    QUALNAME = 'securePasswordKdfAlgoUnknown'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class SecurePasswordKdfAlgoPBKDF2HMACSHA512iter100000(TLObject):
    """
    TL: securePasswordKdfAlgoPBKDF2HMACSHA512iter100000  (0xbbf2dda0)
    Type: SecurePasswordKdfAlgo

    salt: bytes
    """
    CONSTRUCTOR_ID = 0xbbf2dda0
    QUALNAME = 'securePasswordKdfAlgoPBKDF2HMACSHA512iter100000'
    _PARAMS = (
        ('salt', 'salt', 'bytes'),
    )

    def __init__(self, salt: bytes):
        self.salt = salt


@register
class SecurePasswordKdfAlgoSHA512(TLObject):
    """
    TL: securePasswordKdfAlgoSHA512  (0x86471d92)
    Type: SecurePasswordKdfAlgo

    salt: bytes
    """
    CONSTRUCTOR_ID = 0x86471d92
    QUALNAME = 'securePasswordKdfAlgoSHA512'
    _PARAMS = (
        ('salt', 'salt', 'bytes'),
    )

    def __init__(self, salt: bytes):
        self.salt = salt


@register
class SecureSecretSettings(TLObject):
    """
    TL: secureSecretSettings  (0x1527bcac)
    Type: SecureSecretSettings

    secure_algo: SecurePasswordKdfAlgo
    secure_secret: bytes
    secure_secret_id: long
    """
    CONSTRUCTOR_ID = 0x1527bcac
    QUALNAME = 'secureSecretSettings'
    _PARAMS = (
        ('secure_algo', 'secure_algo', 'SecurePasswordKdfAlgo'),
        ('secure_secret', 'secure_secret', 'bytes'),
        ('secure_secret_id', 'secure_secret_id', 'long'),
    )

    def __init__(self, secure_algo: 'TLObject', secure_secret: bytes, secure_secret_id: int):
        self.secure_algo = secure_algo
        self.secure_secret = secure_secret
        self.secure_secret_id = secure_secret_id


@register
class InputCheckPasswordEmpty(TLObject):
    """
    TL: inputCheckPasswordEmpty  (0x9880f658)
    Type: InputCheckPasswordSRP
    """
    CONSTRUCTOR_ID = 0x9880f658
    QUALNAME = 'inputCheckPasswordEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputCheckPasswordSRP(TLObject):
    """
    TL: inputCheckPasswordSRP  (0xd27ff082)
    Type: InputCheckPasswordSRP

    srp_id: long
    a: bytes
    m1: bytes
    """
    CONSTRUCTOR_ID = 0xd27ff082
    QUALNAME = 'inputCheckPasswordSRP'
    _PARAMS = (
        ('srp_id', 'srp_id', 'long'),
        ('a', 'A', 'bytes'),
        ('m1', 'M1', 'bytes'),
    )

    def __init__(self, srp_id: int, a: bytes, m1: bytes):
        self.srp_id = srp_id
        self.a = a
        self.m1 = m1


@register
class SecureRequiredType(TLObject):
    """
    TL: secureRequiredType  (0x829d99da)
    Type: SecureRequiredType

    native_names: flags.0?true
    selfie_required: flags.1?true
    translation_required: flags.2?true
    type: SecureValueType
    """
    CONSTRUCTOR_ID = 0x829d99da
    QUALNAME = 'secureRequiredType'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('native_names', 'native_names', 'flags.0?true'),
        ('selfie_required', 'selfie_required', 'flags.1?true'),
        ('translation_required', 'translation_required', 'flags.2?true'),
        ('type', 'type', 'SecureValueType'),
    )

    def __init__(self, type: 'TLObject', native_names: bool = None, selfie_required: bool = None, translation_required: bool = None):
        self.native_names = native_names
        self.selfie_required = selfie_required
        self.translation_required = translation_required
        self.type = type


@register
class SecureRequiredTypeOneOf(TLObject):
    """
    TL: secureRequiredTypeOneOf  (0x027477b4)
    Type: SecureRequiredType

    types: Vector<SecureRequiredType>
    """
    CONSTRUCTOR_ID = 0x027477b4
    QUALNAME = 'secureRequiredTypeOneOf'
    _PARAMS = (
        ('types', 'types', 'Vector<SecureRequiredType>'),
    )

    def __init__(self, types: list):
        self.types = types


@register
class InputAppEvent(TLObject):
    """
    TL: inputAppEvent  (0x1d1b1245)
    Type: InputAppEvent

    time: double
    type: string
    peer: long
    data: JSONValue
    """
    CONSTRUCTOR_ID = 0x1d1b1245
    QUALNAME = 'inputAppEvent'
    _PARAMS = (
        ('time', 'time', 'double'),
        ('type', 'type', 'string'),
        ('peer', 'peer', 'long'),
        ('data', 'data', 'JSONValue'),
    )

    def __init__(self, time: float, type: str, peer: int, data: 'TLObject'):
        self.time = time
        self.type = type
        self.peer = peer
        self.data = data


@register
class JsonObjectValue(TLObject):
    """
    TL: jsonObjectValue  (0xc0de1bd9)
    Type: JSONObjectValue

    key: string
    value: JSONValue
    """
    CONSTRUCTOR_ID = 0xc0de1bd9
    QUALNAME = 'jsonObjectValue'
    _PARAMS = (
        ('key', 'key', 'string'),
        ('value', 'value', 'JSONValue'),
    )

    def __init__(self, key: str, value: 'TLObject'):
        self.key = key
        self.value = value


@register
class JsonNull(TLObject):
    """
    TL: jsonNull  (0x3f6d7b68)
    Type: JSONValue
    """
    CONSTRUCTOR_ID = 0x3f6d7b68
    QUALNAME = 'jsonNull'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class JsonBool(TLObject):
    """
    TL: jsonBool  (0xc7345e6a)
    Type: JSONValue

    value: Bool
    """
    CONSTRUCTOR_ID = 0xc7345e6a
    QUALNAME = 'jsonBool'
    _PARAMS = (
        ('value', 'value', 'Bool'),
    )

    def __init__(self, value: bool):
        self.value = value


@register
class JsonNumber(TLObject):
    """
    TL: jsonNumber  (0x2be0dfa4)
    Type: JSONValue

    value: double
    """
    CONSTRUCTOR_ID = 0x2be0dfa4
    QUALNAME = 'jsonNumber'
    _PARAMS = (
        ('value', 'value', 'double'),
    )

    def __init__(self, value: float):
        self.value = value


@register
class JsonString(TLObject):
    """
    TL: jsonString  (0xb71e767a)
    Type: JSONValue

    value: string
    """
    CONSTRUCTOR_ID = 0xb71e767a
    QUALNAME = 'jsonString'
    _PARAMS = (
        ('value', 'value', 'string'),
    )

    def __init__(self, value: str):
        self.value = value


@register
class JsonArray(TLObject):
    """
    TL: jsonArray  (0xf7444763)
    Type: JSONValue

    value: Vector<JSONValue>
    """
    CONSTRUCTOR_ID = 0xf7444763
    QUALNAME = 'jsonArray'
    _PARAMS = (
        ('value', 'value', 'Vector<JSONValue>'),
    )

    def __init__(self, value: list):
        self.value = value


@register
class JsonObject(TLObject):
    """
    TL: jsonObject  (0x99c1d49d)
    Type: JSONValue

    value: Vector<JSONObjectValue>
    """
    CONSTRUCTOR_ID = 0x99c1d49d
    QUALNAME = 'jsonObject'
    _PARAMS = (
        ('value', 'value', 'Vector<JSONObjectValue>'),
    )

    def __init__(self, value: list):
        self.value = value


@register
class PageTableCell(TLObject):
    """
    TL: pageTableCell  (0x34566b6a)
    Type: PageTableCell

    header: flags.0?true
    align_center: flags.3?true
    align_right: flags.4?true
    valign_middle: flags.5?true
    valign_bottom: flags.6?true
    text: flags.7?RichText
    colspan: flags.1?int
    rowspan: flags.2?int
    """
    CONSTRUCTOR_ID = 0x34566b6a
    QUALNAME = 'pageTableCell'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('header', 'header', 'flags.0?true'),
        ('align_center', 'align_center', 'flags.3?true'),
        ('align_right', 'align_right', 'flags.4?true'),
        ('valign_middle', 'valign_middle', 'flags.5?true'),
        ('valign_bottom', 'valign_bottom', 'flags.6?true'),
        ('text', 'text', 'flags.7?RichText'),
        ('colspan', 'colspan', 'flags.1?int'),
        ('rowspan', 'rowspan', 'flags.2?int'),
    )

    def __init__(self, header: bool = None, align_center: bool = None, align_right: bool = None, valign_middle: bool = None, valign_bottom: bool = None, text: 'TLObject' = None, colspan: int = None, rowspan: int = None):
        self.header = header
        self.align_center = align_center
        self.align_right = align_right
        self.valign_middle = valign_middle
        self.valign_bottom = valign_bottom
        self.text = text
        self.colspan = colspan
        self.rowspan = rowspan


@register
class PageTableRow(TLObject):
    """
    TL: pageTableRow  (0xe0c0c5e5)
    Type: PageTableRow

    cells: Vector<PageTableCell>
    """
    CONSTRUCTOR_ID = 0xe0c0c5e5
    QUALNAME = 'pageTableRow'
    _PARAMS = (
        ('cells', 'cells', 'Vector<PageTableCell>'),
    )

    def __init__(self, cells: list):
        self.cells = cells


@register
class PageCaption(TLObject):
    """
    TL: pageCaption  (0x6f747657)
    Type: PageCaption

    text: RichText
    credit: RichText
    """
    CONSTRUCTOR_ID = 0x6f747657
    QUALNAME = 'pageCaption'
    _PARAMS = (
        ('text', 'text', 'RichText'),
        ('credit', 'credit', 'RichText'),
    )

    def __init__(self, text: 'TLObject', credit: 'TLObject'):
        self.text = text
        self.credit = credit


@register
class PageListItemText(TLObject):
    """
    TL: pageListItemText  (0xb92fb6cd)
    Type: PageListItem

    text: RichText
    """
    CONSTRUCTOR_ID = 0xb92fb6cd
    QUALNAME = 'pageListItemText'
    _PARAMS = (
        ('text', 'text', 'RichText'),
    )

    def __init__(self, text: 'TLObject'):
        self.text = text


@register
class PageListItemBlocks(TLObject):
    """
    TL: pageListItemBlocks  (0x25e073fc)
    Type: PageListItem

    blocks: Vector<PageBlock>
    """
    CONSTRUCTOR_ID = 0x25e073fc
    QUALNAME = 'pageListItemBlocks'
    _PARAMS = (
        ('blocks', 'blocks', 'Vector<PageBlock>'),
    )

    def __init__(self, blocks: list):
        self.blocks = blocks


@register
class PageListOrderedItemText(TLObject):
    """
    TL: pageListOrderedItemText  (0x5e068047)
    Type: PageListOrderedItem

    num: string
    text: RichText
    """
    CONSTRUCTOR_ID = 0x5e068047
    QUALNAME = 'pageListOrderedItemText'
    _PARAMS = (
        ('num', 'num', 'string'),
        ('text', 'text', 'RichText'),
    )

    def __init__(self, num: str, text: 'TLObject'):
        self.num = num
        self.text = text


@register
class PageListOrderedItemBlocks(TLObject):
    """
    TL: pageListOrderedItemBlocks  (0x98dd8936)
    Type: PageListOrderedItem

    num: string
    blocks: Vector<PageBlock>
    """
    CONSTRUCTOR_ID = 0x98dd8936
    QUALNAME = 'pageListOrderedItemBlocks'
    _PARAMS = (
        ('num', 'num', 'string'),
        ('blocks', 'blocks', 'Vector<PageBlock>'),
    )

    def __init__(self, num: str, blocks: list):
        self.num = num
        self.blocks = blocks


@register
class PageRelatedArticle(TLObject):
    """
    TL: pageRelatedArticle  (0xb390dc08)
    Type: PageRelatedArticle

    url: string
    webpage_id: long
    title: flags.0?string
    description: flags.1?string
    photo_id: flags.2?long
    author: flags.3?string
    published_date: flags.4?int
    """
    CONSTRUCTOR_ID = 0xb390dc08
    QUALNAME = 'pageRelatedArticle'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('url', 'url', 'string'),
        ('webpage_id', 'webpage_id', 'long'),
        ('title', 'title', 'flags.0?string'),
        ('description', 'description', 'flags.1?string'),
        ('photo_id', 'photo_id', 'flags.2?long'),
        ('author', 'author', 'flags.3?string'),
        ('published_date', 'published_date', 'flags.4?int'),
    )

    def __init__(self, url: str, webpage_id: int, title: str = None, description: str = None, photo_id: int = None, author: str = None, published_date: int = None):
        self.url = url
        self.webpage_id = webpage_id
        self.title = title
        self.description = description
        self.photo_id = photo_id
        self.author = author
        self.published_date = published_date


@register
class Page(TLObject):
    """
    TL: page  (0x98657f0d)
    Type: Page

    part: flags.0?true
    rtl: flags.1?true
    v2: flags.2?true
    url: string
    blocks: Vector<PageBlock>
    photos: Vector<Photo>
    documents: Vector<Document>
    views: flags.3?int
    """
    CONSTRUCTOR_ID = 0x98657f0d
    QUALNAME = 'page'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('part', 'part', 'flags.0?true'),
        ('rtl', 'rtl', 'flags.1?true'),
        ('v2', 'v2', 'flags.2?true'),
        ('url', 'url', 'string'),
        ('blocks', 'blocks', 'Vector<PageBlock>'),
        ('photos', 'photos', 'Vector<Photo>'),
        ('documents', 'documents', 'Vector<Document>'),
        ('views', 'views', 'flags.3?int'),
    )

    def __init__(self, url: str, blocks: list, photos: list, documents: list, part: bool = None, rtl: bool = None, v2: bool = None, views: int = None):
        self.part = part
        self.rtl = rtl
        self.v2 = v2
        self.url = url
        self.blocks = blocks
        self.photos = photos
        self.documents = documents
        self.views = views


@register
class PollAnswer(TLObject):
    """
    TL: pollAnswer  (0x6ca9c2e9)
    Type: PollAnswer

    text: string
    option: bytes
    """
    CONSTRUCTOR_ID = 0x6ca9c2e9
    QUALNAME = 'pollAnswer'
    _PARAMS = (
        ('text', 'text', 'string'),
        ('option', 'option', 'bytes'),
    )

    def __init__(self, text: str, option: bytes):
        self.text = text
        self.option = option


@register
class Poll(TLObject):
    """
    TL: poll  (0x86e18161)
    Type: Poll

    id: long
    closed: flags.0?true
    public_voters: flags.1?true
    multiple_choice: flags.2?true
    quiz: flags.3?true
    question: string
    answers: Vector<PollAnswer>
    close_period: flags.4?int
    close_date: flags.5?int
    """
    CONSTRUCTOR_ID = 0x86e18161
    QUALNAME = 'poll'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('flags', 'flags', FLAGS_MARK),
        ('closed', 'closed', 'flags.0?true'),
        ('public_voters', 'public_voters', 'flags.1?true'),
        ('multiple_choice', 'multiple_choice', 'flags.2?true'),
        ('quiz', 'quiz', 'flags.3?true'),
        ('question', 'question', 'string'),
        ('answers', 'answers', 'Vector<PollAnswer>'),
        ('close_period', 'close_period', 'flags.4?int'),
        ('close_date', 'close_date', 'flags.5?int'),
    )

    def __init__(self, id: int, question: str, answers: list, closed: bool = None, public_voters: bool = None, multiple_choice: bool = None, quiz: bool = None, close_period: int = None, close_date: int = None):
        self.id = id
        self.closed = closed
        self.public_voters = public_voters
        self.multiple_choice = multiple_choice
        self.quiz = quiz
        self.question = question
        self.answers = answers
        self.close_period = close_period
        self.close_date = close_date


@register
class PollAnswerVoters(TLObject):
    """
    TL: pollAnswerVoters  (0x3b6ddad2)
    Type: PollAnswerVoters

    chosen: flags.0?true
    correct: flags.1?true
    option: bytes
    voters: int
    """
    CONSTRUCTOR_ID = 0x3b6ddad2
    QUALNAME = 'pollAnswerVoters'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('chosen', 'chosen', 'flags.0?true'),
        ('correct', 'correct', 'flags.1?true'),
        ('option', 'option', 'bytes'),
        ('voters', 'voters', 'int'),
    )

    def __init__(self, option: bytes, voters: int, chosen: bool = None, correct: bool = None):
        self.chosen = chosen
        self.correct = correct
        self.option = option
        self.voters = voters


@register
class PollResults(TLObject):
    """
    TL: pollResults  (0xdcb82ea3)
    Type: PollResults

    min: flags.0?true
    results: flags.1?Vector<PollAnswerVoters>
    total_voters: flags.2?int
    recent_voters: flags.3?Vector<long>
    solution: flags.4?string
    solution_entities: flags.4?Vector<MessageEntity>
    """
    CONSTRUCTOR_ID = 0xdcb82ea3
    QUALNAME = 'pollResults'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('min', 'min', 'flags.0?true'),
        ('results', 'results', 'flags.1?Vector<PollAnswerVoters>'),
        ('total_voters', 'total_voters', 'flags.2?int'),
        ('recent_voters', 'recent_voters', 'flags.3?Vector<long>'),
        ('solution', 'solution', 'flags.4?string'),
        ('solution_entities', 'solution_entities', 'flags.4?Vector<MessageEntity>'),
    )

    def __init__(self, min: bool = None, results: list = None, total_voters: int = None, recent_voters: list = None, solution: str = None, solution_entities: list = None):
        self.min = min
        self.results = results
        self.total_voters = total_voters
        self.recent_voters = recent_voters
        self.solution = solution
        self.solution_entities = solution_entities


@register
class ChatOnlines(TLObject):
    """
    TL: chatOnlines  (0xf041e250)
    Type: ChatOnlines

    onlines: int
    """
    CONSTRUCTOR_ID = 0xf041e250
    QUALNAME = 'chatOnlines'
    _PARAMS = (
        ('onlines', 'onlines', 'int'),
    )

    def __init__(self, onlines: int):
        self.onlines = onlines


@register
class StatsURL(TLObject):
    """
    TL: statsURL  (0x47a971e0)
    Type: StatsURL

    url: string
    """
    CONSTRUCTOR_ID = 0x47a971e0
    QUALNAME = 'statsURL'
    _PARAMS = (
        ('url', 'url', 'string'),
    )

    def __init__(self, url: str):
        self.url = url


@register
class ChatAdminRights(TLObject):
    """
    TL: chatAdminRights  (0x5fb224d5)
    Type: ChatAdminRights

    change_info: flags.0?true
    post_messages: flags.1?true
    edit_messages: flags.2?true
    delete_messages: flags.3?true
    ban_users: flags.4?true
    invite_users: flags.5?true
    pin_messages: flags.7?true
    add_admins: flags.9?true
    anonymous: flags.10?true
    manage_call: flags.11?true
    other: flags.12?true
    post_live: flags.20?true
    """
    CONSTRUCTOR_ID = 0x5fb224d5
    QUALNAME = 'chatAdminRights'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('change_info', 'change_info', 'flags.0?true'),
        ('post_messages', 'post_messages', 'flags.1?true'),
        ('edit_messages', 'edit_messages', 'flags.2?true'),
        ('delete_messages', 'delete_messages', 'flags.3?true'),
        ('ban_users', 'ban_users', 'flags.4?true'),
        ('invite_users', 'invite_users', 'flags.5?true'),
        ('pin_messages', 'pin_messages', 'flags.7?true'),
        ('add_admins', 'add_admins', 'flags.9?true'),
        ('anonymous', 'anonymous', 'flags.10?true'),
        ('manage_call', 'manage_call', 'flags.11?true'),
        ('other', 'other', 'flags.12?true'),
        ('post_live', 'post_live', 'flags.20?true'),
    )

    def __init__(self, change_info: bool = None, post_messages: bool = None, edit_messages: bool = None, delete_messages: bool = None, ban_users: bool = None, invite_users: bool = None, pin_messages: bool = None, add_admins: bool = None, anonymous: bool = None, manage_call: bool = None, other: bool = None, post_live: bool = None):
        self.change_info = change_info
        self.post_messages = post_messages
        self.edit_messages = edit_messages
        self.delete_messages = delete_messages
        self.ban_users = ban_users
        self.invite_users = invite_users
        self.pin_messages = pin_messages
        self.add_admins = add_admins
        self.anonymous = anonymous
        self.manage_call = manage_call
        self.other = other
        self.post_live = post_live


@register
class ChatBannedRights(TLObject):
    """
    TL: chatBannedRights  (0x9f120418)
    Type: ChatBannedRights

    view_messages: flags.0?true
    send_messages: flags.1?true
    send_media: flags.2?true
    send_stickers: flags.3?true
    send_gifs: flags.4?true
    send_games: flags.5?true
    send_inline: flags.6?true
    send_polls: flags.8?true
    change_info: flags.10?true
    embed_links: flags.12?true
    view_participants: flags.13?true
    invite_users: flags.15?true
    pin_messages: flags.17?true
    send_forwarded_messages: flags.11?true
    until_date: int
    """
    CONSTRUCTOR_ID = 0x9f120418
    QUALNAME = 'chatBannedRights'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('view_messages', 'view_messages', 'flags.0?true'),
        ('send_messages', 'send_messages', 'flags.1?true'),
        ('send_media', 'send_media', 'flags.2?true'),
        ('send_stickers', 'send_stickers', 'flags.3?true'),
        ('send_gifs', 'send_gifs', 'flags.4?true'),
        ('send_games', 'send_games', 'flags.5?true'),
        ('send_inline', 'send_inline', 'flags.6?true'),
        ('send_polls', 'send_polls', 'flags.8?true'),
        ('change_info', 'change_info', 'flags.10?true'),
        ('embed_links', 'embed_links', 'flags.12?true'),
        ('view_participants', 'view_participants', 'flags.13?true'),
        ('invite_users', 'invite_users', 'flags.15?true'),
        ('pin_messages', 'pin_messages', 'flags.17?true'),
        ('send_forwarded_messages', 'send_forwarded_messages', 'flags.11?true'),
        ('until_date', 'until_date', 'int'),
    )

    def __init__(self, until_date: int, view_messages: bool = None, send_messages: bool = None, send_media: bool = None, send_stickers: bool = None, send_gifs: bool = None, send_games: bool = None, send_inline: bool = None, send_polls: bool = None, change_info: bool = None, embed_links: bool = None, view_participants: bool = None, invite_users: bool = None, pin_messages: bool = None, send_forwarded_messages: bool = None):
        self.view_messages = view_messages
        self.send_messages = send_messages
        self.send_media = send_media
        self.send_stickers = send_stickers
        self.send_gifs = send_gifs
        self.send_games = send_games
        self.send_inline = send_inline
        self.send_polls = send_polls
        self.change_info = change_info
        self.embed_links = embed_links
        self.view_participants = view_participants
        self.invite_users = invite_users
        self.pin_messages = pin_messages
        self.send_forwarded_messages = send_forwarded_messages
        self.until_date = until_date


@register
class InputWallPaper(TLObject):
    """
    TL: inputWallPaper  (0xe630b979)
    Type: InputWallPaper

    id: long
    access_hash: long
    """
    CONSTRUCTOR_ID = 0xe630b979
    QUALNAME = 'inputWallPaper'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
    )

    def __init__(self, id: int, access_hash: int):
        self.id = id
        self.access_hash = access_hash


@register
class InputWallPaperSlug(TLObject):
    """
    TL: inputWallPaperSlug  (0x72091c80)
    Type: InputWallPaper

    slug: string
    """
    CONSTRUCTOR_ID = 0x72091c80
    QUALNAME = 'inputWallPaperSlug'
    _PARAMS = (
        ('slug', 'slug', 'string'),
    )

    def __init__(self, slug: str):
        self.slug = slug


@register
class InputWallPaperNoFile(TLObject):
    """
    TL: inputWallPaperNoFile  (0x967a462e)
    Type: InputWallPaper

    id: long
    """
    CONSTRUCTOR_ID = 0x967a462e
    QUALNAME = 'inputWallPaperNoFile'
    _PARAMS = (
        ('id', 'id', 'long'),
    )

    def __init__(self, id: int):
        self.id = id


@register
class CodeSettings(TLObject):
    """
    TL: codeSettings  (0xdebebe83)
    Type: CodeSettings

    allow_flashcall: flags.0?true
    current_number: flags.1?true
    allow_app_hash: flags.4?true
    """
    CONSTRUCTOR_ID = 0xdebebe83
    QUALNAME = 'codeSettings'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('allow_flashcall', 'allow_flashcall', 'flags.0?true'),
        ('current_number', 'current_number', 'flags.1?true'),
        ('allow_app_hash', 'allow_app_hash', 'flags.4?true'),
    )

    def __init__(self, allow_flashcall: bool = None, current_number: bool = None, allow_app_hash: bool = None):
        self.allow_flashcall = allow_flashcall
        self.current_number = current_number
        self.allow_app_hash = allow_app_hash


@register
class WallPaperSettings(TLObject):
    """
    TL: wallPaperSettings  (0x1dc1bca4)
    Type: WallPaperSettings

    blur: flags.1?true
    motion: flags.2?true
    background_color: flags.0?int
    second_background_color: flags.4?int
    third_background_color: flags.5?int
    fourth_background_color: flags.6?int
    intensity: flags.3?int
    rotation: flags.4?int
    """
    CONSTRUCTOR_ID = 0x1dc1bca4
    QUALNAME = 'wallPaperSettings'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('blur', 'blur', 'flags.1?true'),
        ('motion', 'motion', 'flags.2?true'),
        ('background_color', 'background_color', 'flags.0?int'),
        ('second_background_color', 'second_background_color', 'flags.4?int'),
        ('third_background_color', 'third_background_color', 'flags.5?int'),
        ('fourth_background_color', 'fourth_background_color', 'flags.6?int'),
        ('intensity', 'intensity', 'flags.3?int'),
        ('rotation', 'rotation', 'flags.4?int'),
    )

    def __init__(self, blur: bool = None, motion: bool = None, background_color: int = None, second_background_color: int = None, third_background_color: int = None, fourth_background_color: int = None, intensity: int = None, rotation: int = None):
        self.blur = blur
        self.motion = motion
        self.background_color = background_color
        self.second_background_color = second_background_color
        self.third_background_color = third_background_color
        self.fourth_background_color = fourth_background_color
        self.intensity = intensity
        self.rotation = rotation


@register
class AutoDownloadSettings(TLObject):
    """
    TL: autoDownloadSettings  (0xe04232f3)
    Type: AutoDownloadSettings

    disabled: flags.0?true
    video_preload_large: flags.1?true
    audio_preload_next: flags.2?true
    phonecalls_less_data: flags.3?true
    photo_size_max: int
    video_size_max: int
    file_size_max: int
    video_upload_maxbitrate: int
    """
    CONSTRUCTOR_ID = 0xe04232f3
    QUALNAME = 'autoDownloadSettings'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('disabled', 'disabled', 'flags.0?true'),
        ('video_preload_large', 'video_preload_large', 'flags.1?true'),
        ('audio_preload_next', 'audio_preload_next', 'flags.2?true'),
        ('phonecalls_less_data', 'phonecalls_less_data', 'flags.3?true'),
        ('photo_size_max', 'photo_size_max', 'int'),
        ('video_size_max', 'video_size_max', 'int'),
        ('file_size_max', 'file_size_max', 'int'),
        ('video_upload_maxbitrate', 'video_upload_maxbitrate', 'int'),
    )

    def __init__(self, photo_size_max: int, video_size_max: int, file_size_max: int, video_upload_maxbitrate: int, disabled: bool = None, video_preload_large: bool = None, audio_preload_next: bool = None, phonecalls_less_data: bool = None):
        self.disabled = disabled
        self.video_preload_large = video_preload_large
        self.audio_preload_next = audio_preload_next
        self.phonecalls_less_data = phonecalls_less_data
        self.photo_size_max = photo_size_max
        self.video_size_max = video_size_max
        self.file_size_max = file_size_max
        self.video_upload_maxbitrate = video_upload_maxbitrate


@register
class EmojiKeyword(TLObject):
    """
    TL: emojiKeyword  (0xd5b3b9f9)
    Type: EmojiKeyword

    keyword: string
    emoticons: Vector<string>
    """
    CONSTRUCTOR_ID = 0xd5b3b9f9
    QUALNAME = 'emojiKeyword'
    _PARAMS = (
        ('keyword', 'keyword', 'string'),
        ('emoticons', 'emoticons', 'Vector<string>'),
    )

    def __init__(self, keyword: str, emoticons: list):
        self.keyword = keyword
        self.emoticons = emoticons


@register
class EmojiKeywordDeleted(TLObject):
    """
    TL: emojiKeywordDeleted  (0x236df622)
    Type: EmojiKeyword

    keyword: string
    emoticons: Vector<string>
    """
    CONSTRUCTOR_ID = 0x236df622
    QUALNAME = 'emojiKeywordDeleted'
    _PARAMS = (
        ('keyword', 'keyword', 'string'),
        ('emoticons', 'emoticons', 'Vector<string>'),
    )

    def __init__(self, keyword: str, emoticons: list):
        self.keyword = keyword
        self.emoticons = emoticons


@register
class EmojiKeywordsDifference(TLObject):
    """
    TL: emojiKeywordsDifference  (0x5cc761bd)
    Type: EmojiKeywordsDifference

    lang_code: string
    from_version: int
    version: int
    keywords: Vector<EmojiKeyword>
    """
    CONSTRUCTOR_ID = 0x5cc761bd
    QUALNAME = 'emojiKeywordsDifference'
    _PARAMS = (
        ('lang_code', 'lang_code', 'string'),
        ('from_version', 'from_version', 'int'),
        ('version', 'version', 'int'),
        ('keywords', 'keywords', 'Vector<EmojiKeyword>'),
    )

    def __init__(self, lang_code: str, from_version: int, version: int, keywords: list):
        self.lang_code = lang_code
        self.from_version = from_version
        self.version = version
        self.keywords = keywords


@register
class EmojiURL(TLObject):
    """
    TL: emojiURL  (0xa575739d)
    Type: EmojiURL

    url: string
    """
    CONSTRUCTOR_ID = 0xa575739d
    QUALNAME = 'emojiURL'
    _PARAMS = (
        ('url', 'url', 'string'),
    )

    def __init__(self, url: str):
        self.url = url


@register
class EmojiLanguage(TLObject):
    """
    TL: emojiLanguage  (0xb3fb5361)
    Type: EmojiLanguage

    lang_code: string
    """
    CONSTRUCTOR_ID = 0xb3fb5361
    QUALNAME = 'emojiLanguage'
    _PARAMS = (
        ('lang_code', 'lang_code', 'string'),
    )

    def __init__(self, lang_code: str):
        self.lang_code = lang_code


@register
class Folder(TLObject):
    """
    TL: folder  (0xff544e65)
    Type: Folder

    autofill_new_broadcasts: flags.0?true
    autofill_public_groups: flags.1?true
    autofill_new_correspondents: flags.2?true
    id: int
    title: string
    photo: flags.3?ChatPhoto
    """
    CONSTRUCTOR_ID = 0xff544e65
    QUALNAME = 'folder'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('autofill_new_broadcasts', 'autofill_new_broadcasts', 'flags.0?true'),
        ('autofill_public_groups', 'autofill_public_groups', 'flags.1?true'),
        ('autofill_new_correspondents', 'autofill_new_correspondents', 'flags.2?true'),
        ('id', 'id', 'int'),
        ('title', 'title', 'string'),
        ('photo', 'photo', 'flags.3?ChatPhoto'),
    )

    def __init__(self, id: int, title: str, autofill_new_broadcasts: bool = None, autofill_public_groups: bool = None, autofill_new_correspondents: bool = None, photo: 'TLObject' = None):
        self.autofill_new_broadcasts = autofill_new_broadcasts
        self.autofill_public_groups = autofill_public_groups
        self.autofill_new_correspondents = autofill_new_correspondents
        self.id = id
        self.title = title
        self.photo = photo


@register
class InputFolderPeer(TLObject):
    """
    TL: inputFolderPeer  (0xfbd2c296)
    Type: InputFolderPeer

    peer: InputPeer
    folder_id: int
    """
    CONSTRUCTOR_ID = 0xfbd2c296
    QUALNAME = 'inputFolderPeer'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('folder_id', 'folder_id', 'int'),
    )

    def __init__(self, peer: 'TLObject', folder_id: int):
        self.peer = peer
        self.folder_id = folder_id


@register
class FolderPeer(TLObject):
    """
    TL: folderPeer  (0xe9baa668)
    Type: FolderPeer

    peer: Peer
    folder_id: int
    """
    CONSTRUCTOR_ID = 0xe9baa668
    QUALNAME = 'folderPeer'
    _PARAMS = (
        ('peer', 'peer', 'Peer'),
        ('folder_id', 'folder_id', 'int'),
    )

    def __init__(self, peer: 'TLObject', folder_id: int):
        self.peer = peer
        self.folder_id = folder_id


@register
class UrlAuthResultRequest(TLObject):
    """
    TL: urlAuthResultRequest  (0x92d33a0e)
    Type: UrlAuthResult

    request_write_access: flags.0?true
    bot: User
    domain: string
    """
    CONSTRUCTOR_ID = 0x92d33a0e
    QUALNAME = 'urlAuthResultRequest'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('request_write_access', 'request_write_access', 'flags.0?true'),
        ('bot', 'bot', 'User'),
        ('domain', 'domain', 'string'),
    )

    def __init__(self, bot: 'TLObject', domain: str, request_write_access: bool = None):
        self.request_write_access = request_write_access
        self.bot = bot
        self.domain = domain


@register
class UrlAuthResultAccepted(TLObject):
    """
    TL: urlAuthResultAccepted  (0x8f8c0e4e)
    Type: UrlAuthResult

    url: string
    """
    CONSTRUCTOR_ID = 0x8f8c0e4e
    QUALNAME = 'urlAuthResultAccepted'
    _PARAMS = (
        ('url', 'url', 'string'),
    )

    def __init__(self, url: str):
        self.url = url


@register
class UrlAuthResultDefault(TLObject):
    """
    TL: urlAuthResultDefault  (0xa9d6db1f)
    Type: UrlAuthResult
    """
    CONSTRUCTOR_ID = 0xa9d6db1f
    QUALNAME = 'urlAuthResultDefault'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class ChannelLocationEmpty(TLObject):
    """
    TL: channelLocationEmpty  (0xbfb5ad8b)
    Type: ChannelLocation
    """
    CONSTRUCTOR_ID = 0xbfb5ad8b
    QUALNAME = 'channelLocationEmpty'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class ChannelLocation(TLObject):
    """
    TL: channelLocation  (0x209b82db)
    Type: ChannelLocation

    geo_point: GeoPoint
    address: string
    """
    CONSTRUCTOR_ID = 0x209b82db
    QUALNAME = 'channelLocation'
    _PARAMS = (
        ('geo_point', 'geo_point', 'GeoPoint'),
        ('address', 'address', 'string'),
    )

    def __init__(self, geo_point: 'TLObject', address: str):
        self.geo_point = geo_point
        self.address = address


@register
class BusinessLocation(TLObject):
    """
    TL: businessLocation  (0xac5c1af7)
    Type: BusinessLocation

    geo_point: flags.0?GeoPoint
    address: string
    """
    CONSTRUCTOR_ID = 0xac5c1af7
    QUALNAME = 'businessLocation'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('geo_point', 'geo_point', 'flags.0?GeoPoint'),
        ('address', 'address', 'string'),
    )

    def __init__(self, address: str, geo_point: 'TLObject' = None):
        self.geo_point = geo_point
        self.address = address


@register
class PeerLocated(TLObject):
    """
    TL: peerLocated  (0xca461b5d)
    Type: PeerLocated

    peer: Peer
    expires: int
    distance: int
    """
    CONSTRUCTOR_ID = 0xca461b5d
    QUALNAME = 'peerLocated'
    _PARAMS = (
        ('peer', 'peer', 'Peer'),
        ('expires', 'expires', 'int'),
        ('distance', 'distance', 'int'),
    )

    def __init__(self, peer: 'TLObject', expires: int, distance: int):
        self.peer = peer
        self.expires = expires
        self.distance = distance


@register
class PeerSelfLocated(TLObject):
    """
    TL: peerSelfLocated  (0xf8ec284b)
    Type: PeerLocated

    expires: int
    """
    CONSTRUCTOR_ID = 0xf8ec284b
    QUALNAME = 'peerSelfLocated'
    _PARAMS = (
        ('expires', 'expires', 'int'),
    )

    def __init__(self, expires: int):
        self.expires = expires


@register
class RestrictionReason(TLObject):
    """
    TL: restrictionReason  (0xd072acb4)
    Type: RestrictionReason

    platform: string
    reason: string
    text: string
    """
    CONSTRUCTOR_ID = 0xd072acb4
    QUALNAME = 'restrictionReason'
    _PARAMS = (
        ('platform', 'platform', 'string'),
        ('reason', 'reason', 'string'),
        ('text', 'text', 'string'),
    )

    def __init__(self, platform: str, reason: str, text: str):
        self.platform = platform
        self.reason = reason
        self.text = text


@register
class InputTheme(TLObject):
    """
    TL: inputTheme  (0x3c5693e9)
    Type: InputTheme

    id: long
    access_hash: long
    """
    CONSTRUCTOR_ID = 0x3c5693e9
    QUALNAME = 'inputTheme'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
    )

    def __init__(self, id: int, access_hash: int):
        self.id = id
        self.access_hash = access_hash


@register
class InputThemeSlug(TLObject):
    """
    TL: inputThemeSlug  (0xf5890df1)
    Type: InputTheme

    slug: string
    """
    CONSTRUCTOR_ID = 0xf5890df1
    QUALNAME = 'inputThemeSlug'
    _PARAMS = (
        ('slug', 'slug', 'string'),
    )

    def __init__(self, slug: str):
        self.slug = slug


@register
class Theme(TLObject):
    """
    TL: theme  (0xe802b8dc)
    Type: Theme

    creator: flags.0?true
    default: flags.1?true
    for_chat: flags.5?true
    id: long
    access_hash: long
    slug: string
    title: string
    document: flags.2?Document
    settings: flags.3?ThemeSettings
    installs_count: flags.4?int
    """
    CONSTRUCTOR_ID = 0xe802b8dc
    QUALNAME = 'theme'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('creator', 'creator', 'flags.0?true'),
        ('default', 'default', 'flags.1?true'),
        ('for_chat', 'for_chat', 'flags.5?true'),
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('slug', 'slug', 'string'),
        ('title', 'title', 'string'),
        ('document', 'document', 'flags.2?Document'),
        ('settings', 'settings', 'flags.3?ThemeSettings'),
        ('installs_count', 'installs_count', 'flags.4?int'),
    )

    def __init__(self, id: int, access_hash: int, slug: str, title: str, creator: bool = None, default: bool = None, for_chat: bool = None, document: 'TLObject' = None, settings: 'TLObject' = None, installs_count: int = None):
        self.creator = creator
        self.default = default
        self.for_chat = for_chat
        self.id = id
        self.access_hash = access_hash
        self.slug = slug
        self.title = title
        self.document = document
        self.settings = settings
        self.installs_count = installs_count


@register
class BaseThemeClassic(TLObject):
    """
    TL: baseThemeClassic  (0xc3a12462)
    Type: BaseTheme
    """
    CONSTRUCTOR_ID = 0xc3a12462
    QUALNAME = 'baseThemeClassic'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class BaseThemeDay(TLObject):
    """
    TL: baseThemeDay  (0xfbd81688)
    Type: BaseTheme
    """
    CONSTRUCTOR_ID = 0xfbd81688
    QUALNAME = 'baseThemeDay'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class BaseThemeNight(TLObject):
    """
    TL: baseThemeNight  (0xb7b31ea8)
    Type: BaseTheme
    """
    CONSTRUCTOR_ID = 0xb7b31ea8
    QUALNAME = 'baseThemeNight'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class BaseThemeTinted(TLObject):
    """
    TL: baseThemeTinted  (0x6d5f77ee)
    Type: BaseTheme
    """
    CONSTRUCTOR_ID = 0x6d5f77ee
    QUALNAME = 'baseThemeTinted'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class BaseThemeArctic(TLObject):
    """
    TL: baseThemeArctic  (0x5b11125a)
    Type: BaseTheme
    """
    CONSTRUCTOR_ID = 0x5b11125a
    QUALNAME = 'baseThemeArctic'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputThemeSettings(TLObject):
    """
    TL: inputThemeSettings  (0x8fde504f)
    Type: InputThemeSettings

    message_colors_animated: flags.2?true
    base_theme: BaseTheme
    accent_color: int
    outbox_accent_color: flags.3?int
    message_colors: flags.0?Vector<int>
    wallpaper: flags.1?InputWallPaper
    wallpaper_settings: flags.1?WallPaperSettings
    """
    CONSTRUCTOR_ID = 0x8fde504f
    QUALNAME = 'inputThemeSettings'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('message_colors_animated', 'message_colors_animated', 'flags.2?true'),
        ('base_theme', 'base_theme', 'BaseTheme'),
        ('accent_color', 'accent_color', 'int'),
        ('outbox_accent_color', 'outbox_accent_color', 'flags.3?int'),
        ('message_colors', 'message_colors', 'flags.0?Vector<int>'),
        ('wallpaper', 'wallpaper', 'flags.1?InputWallPaper'),
        ('wallpaper_settings', 'wallpaper_settings', 'flags.1?WallPaperSettings'),
    )

    def __init__(self, base_theme: 'TLObject', accent_color: int, message_colors_animated: bool = None, outbox_accent_color: int = None, message_colors: list = None, wallpaper: 'TLObject' = None, wallpaper_settings: 'TLObject' = None):
        self.message_colors_animated = message_colors_animated
        self.base_theme = base_theme
        self.accent_color = accent_color
        self.outbox_accent_color = outbox_accent_color
        self.message_colors = message_colors
        self.wallpaper = wallpaper
        self.wallpaper_settings = wallpaper_settings


@register
class ThemeSettings(TLObject):
    """
    TL: themeSettings  (0xfa58b6d4)
    Type: ThemeSettings

    message_colors_animated: flags.2?true
    base_theme: BaseTheme
    accent_color: int
    outbox_accent_color: flags.3?int
    message_colors: flags.0?Vector<int>
    wallpaper: flags.1?WallPaper
    """
    CONSTRUCTOR_ID = 0xfa58b6d4
    QUALNAME = 'themeSettings'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('message_colors_animated', 'message_colors_animated', 'flags.2?true'),
        ('base_theme', 'base_theme', 'BaseTheme'),
        ('accent_color', 'accent_color', 'int'),
        ('outbox_accent_color', 'outbox_accent_color', 'flags.3?int'),
        ('message_colors', 'message_colors', 'flags.0?Vector<int>'),
        ('wallpaper', 'wallpaper', 'flags.1?WallPaper'),
    )

    def __init__(self, base_theme: 'TLObject', accent_color: int, message_colors_animated: bool = None, outbox_accent_color: int = None, message_colors: list = None, wallpaper: 'TLObject' = None):
        self.message_colors_animated = message_colors_animated
        self.base_theme = base_theme
        self.accent_color = accent_color
        self.outbox_accent_color = outbox_accent_color
        self.message_colors = message_colors
        self.wallpaper = wallpaper


@register
class WebPageAttributeTheme(TLObject):
    """
    TL: webPageAttributeTheme  (0x54b56617)
    Type: WebPageAttribute

    documents: flags.0?Vector<Document>
    settings: flags.1?ThemeSettings
    """
    CONSTRUCTOR_ID = 0x54b56617
    QUALNAME = 'webPageAttributeTheme'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('documents', 'documents', 'flags.0?Vector<Document>'),
        ('settings', 'settings', 'flags.1?ThemeSettings'),
    )

    def __init__(self, documents: list = None, settings: 'TLObject' = None):
        self.documents = documents
        self.settings = settings


@register
class MessageUserVote(TLObject):
    """
    TL: messageUserVote  (0x34d247b4)
    Type: MessageUserVote

    user_id: long
    option: bytes
    date: int
    """
    CONSTRUCTOR_ID = 0x34d247b4
    QUALNAME = 'messageUserVote'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('option', 'option', 'bytes'),
        ('date', 'date', 'int'),
    )

    def __init__(self, user_id: int, option: bytes, date: int):
        self.user_id = user_id
        self.option = option
        self.date = date


@register
class MessageUserVoteInputOption(TLObject):
    """
    TL: messageUserVoteInputOption  (0x3ca5b0ec)
    Type: MessageUserVote

    user_id: long
    date: int
    """
    CONSTRUCTOR_ID = 0x3ca5b0ec
    QUALNAME = 'messageUserVoteInputOption'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('date', 'date', 'int'),
    )

    def __init__(self, user_id: int, date: int):
        self.user_id = user_id
        self.date = date


@register
class MessageUserVoteMultiple(TLObject):
    """
    TL: messageUserVoteMultiple  (0x8a65e557)
    Type: MessageUserVote

    user_id: long
    options: Vector<bytes>
    date: int
    """
    CONSTRUCTOR_ID = 0x8a65e557
    QUALNAME = 'messageUserVoteMultiple'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('options', 'options', 'Vector<bytes>'),
        ('date', 'date', 'int'),
    )

    def __init__(self, user_id: int, options: list, date: int):
        self.user_id = user_id
        self.options = options
        self.date = date


@register
class BankCardOpenUrl(TLObject):
    """
    TL: bankCardOpenUrl  (0xf568028a)
    Type: BankCardOpenUrl

    url: string
    name: string
    """
    CONSTRUCTOR_ID = 0xf568028a
    QUALNAME = 'bankCardOpenUrl'
    _PARAMS = (
        ('url', 'url', 'string'),
        ('name', 'name', 'string'),
    )

    def __init__(self, url: str, name: str):
        self.url = url
        self.name = name


@register
class DialogFilter(TLObject):
    """
    TL: dialogFilter  (0x7438f7e8)
    Type: DialogFilter

    contacts: flags.0?true
    non_contacts: flags.1?true
    groups: flags.2?true
    broadcasts: flags.3?true
    bots: flags.4?true
    admin: flags.5?true
    exclude_muted: flags.11?true
    exclude_read: flags.12?true
    exclude_archived: flags.13?true
    id: int
    title: string
    emoticon: flags.25?string
    pinned_peers: Vector<InputPeer>
    include_peers: Vector<InputPeer>
    exclude_peers: Vector<InputPeer>
    """
    CONSTRUCTOR_ID = 0x7438f7e8
    QUALNAME = 'dialogFilter'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('contacts', 'contacts', 'flags.0?true'),
        ('non_contacts', 'non_contacts', 'flags.1?true'),
        ('groups', 'groups', 'flags.2?true'),
        ('broadcasts', 'broadcasts', 'flags.3?true'),
        ('bots', 'bots', 'flags.4?true'),
        ('admin', 'admin', 'flags.5?true'),
        ('exclude_muted', 'exclude_muted', 'flags.11?true'),
        ('exclude_read', 'exclude_read', 'flags.12?true'),
        ('exclude_archived', 'exclude_archived', 'flags.13?true'),
        ('id', 'id', 'int'),
        ('title', 'title', 'string'),
        ('emoticon', 'emoticon', 'flags.25?string'),
        ('pinned_peers', 'pinned_peers', 'Vector<InputPeer>'),
        ('include_peers', 'include_peers', 'Vector<InputPeer>'),
        ('exclude_peers', 'exclude_peers', 'Vector<InputPeer>'),
    )

    def __init__(self, id: int, title: str, pinned_peers: list, include_peers: list, exclude_peers: list, contacts: bool = None, non_contacts: bool = None, groups: bool = None, broadcasts: bool = None, bots: bool = None, admin: bool = None, exclude_muted: bool = None, exclude_read: bool = None, exclude_archived: bool = None, emoticon: str = None):
        self.contacts = contacts
        self.non_contacts = non_contacts
        self.groups = groups
        self.broadcasts = broadcasts
        self.bots = bots
        self.admin = admin
        self.exclude_muted = exclude_muted
        self.exclude_read = exclude_read
        self.exclude_archived = exclude_archived
        self.id = id
        self.title = title
        self.emoticon = emoticon
        self.pinned_peers = pinned_peers
        self.include_peers = include_peers
        self.exclude_peers = exclude_peers


@register
class DialogFilterSuggested(TLObject):
    """
    TL: dialogFilterSuggested  (0x77744d4a)
    Type: DialogFilterSuggested

    filter: DialogFilter
    description: string
    """
    CONSTRUCTOR_ID = 0x77744d4a
    QUALNAME = 'dialogFilterSuggested'
    _PARAMS = (
        ('filter', 'filter', 'DialogFilter'),
        ('description', 'description', 'string'),
    )

    def __init__(self, filter: 'TLObject', description: str):
        self.filter = filter
        self.description = description


@register
class StatsDateRangeDays(TLObject):
    """
    TL: statsDateRangeDays  (0xb637edaf)
    Type: StatsDateRangeDays

    min_date: int
    max_date: int
    """
    CONSTRUCTOR_ID = 0xb637edaf
    QUALNAME = 'statsDateRangeDays'
    _PARAMS = (
        ('min_date', 'min_date', 'int'),
        ('max_date', 'max_date', 'int'),
    )

    def __init__(self, min_date: int, max_date: int):
        self.min_date = min_date
        self.max_date = max_date


@register
class StatsAbsValueAndPrev(TLObject):
    """
    TL: statsAbsValueAndPrev  (0xcb43acde)
    Type: StatsAbsValueAndPrev

    current: double
    previous: double
    """
    CONSTRUCTOR_ID = 0xcb43acde
    QUALNAME = 'statsAbsValueAndPrev'
    _PARAMS = (
        ('current', 'current', 'double'),
        ('previous', 'previous', 'double'),
    )

    def __init__(self, current: float, previous: float):
        self.current = current
        self.previous = previous


@register
class StatsPercentValue(TLObject):
    """
    TL: statsPercentValue  (0xcbce2fe0)
    Type: StatsPercentValue

    part: double
    total: double
    """
    CONSTRUCTOR_ID = 0xcbce2fe0
    QUALNAME = 'statsPercentValue'
    _PARAMS = (
        ('part', 'part', 'double'),
        ('total', 'total', 'double'),
    )

    def __init__(self, part: float, total: float):
        self.part = part
        self.total = total


@register
class StatsGraphAsync(TLObject):
    """
    TL: statsGraphAsync  (0x4a27eb2d)
    Type: StatsGraph

    token: string
    """
    CONSTRUCTOR_ID = 0x4a27eb2d
    QUALNAME = 'statsGraphAsync'
    _PARAMS = (
        ('token', 'token', 'string'),
    )

    def __init__(self, token: str):
        self.token = token


@register
class StatsGraphError(TLObject):
    """
    TL: statsGraphError  (0xbedc9822)
    Type: StatsGraph

    error: string
    """
    CONSTRUCTOR_ID = 0xbedc9822
    QUALNAME = 'statsGraphError'
    _PARAMS = (
        ('error', 'error', 'string'),
    )

    def __init__(self, error: str):
        self.error = error


@register
class StatsGraph(TLObject):
    """
    TL: statsGraph  (0x8ea464b6)
    Type: StatsGraph

    json: DataJSON
    zoom_token: flags.0?string
    """
    CONSTRUCTOR_ID = 0x8ea464b6
    QUALNAME = 'statsGraph'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('json', 'json', 'DataJSON'),
        ('zoom_token', 'zoom_token', 'flags.0?string'),
    )

    def __init__(self, json: 'TLObject', zoom_token: str = None):
        self.json = json
        self.zoom_token = zoom_token


@register
class MessageInteractionCounters(TLObject):
    """
    TL: messageInteractionCounters  (0xad4fc9bd)
    Type: MessageInteractionCounters

    msg_id: int
    views: int
    forwards: int
    """
    CONSTRUCTOR_ID = 0xad4fc9bd
    QUALNAME = 'messageInteractionCounters'
    _PARAMS = (
        ('msg_id', 'msg_id', 'int'),
        ('views', 'views', 'int'),
        ('forwards', 'forwards', 'int'),
    )

    def __init__(self, msg_id: int, views: int, forwards: int):
        self.msg_id = msg_id
        self.views = views
        self.forwards = forwards


@register
class VideoSize(TLObject):
    """
    TL: videoSize  (0xde33b094)
    Type: VideoSize

    type: string
    w: int
    h: int
    size: int
    video_start_ts: flags.0?double
    """
    CONSTRUCTOR_ID = 0xde33b094
    QUALNAME = 'videoSize'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('type', 'type', 'string'),
        ('w', 'w', 'int'),
        ('h', 'h', 'int'),
        ('size', 'size', 'int'),
        ('video_start_ts', 'video_start_ts', 'flags.0?double'),
    )

    def __init__(self, type: str, w: int, h: int, size: int, video_start_ts: float = None):
        self.type = type
        self.w = w
        self.h = h
        self.size = size
        self.video_start_ts = video_start_ts


@register
class StatsGroupTopPoster(TLObject):
    """
    TL: statsGroupTopPoster  (0x9d04af9b)
    Type: StatsGroupTopPoster

    user_id: long
    messages: int
    avg_chars: int
    """
    CONSTRUCTOR_ID = 0x9d04af9b
    QUALNAME = 'statsGroupTopPoster'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('messages', 'messages', 'int'),
        ('avg_chars', 'avg_chars', 'int'),
    )

    def __init__(self, user_id: int, messages: int, avg_chars: int):
        self.user_id = user_id
        self.messages = messages
        self.avg_chars = avg_chars


@register
class StatsGroupTopAdmin(TLObject):
    """
    TL: statsGroupTopAdmin  (0xd7584c87)
    Type: StatsGroupTopAdmin

    user_id: long
    deleted: int
    kicked: int
    banned: int
    """
    CONSTRUCTOR_ID = 0xd7584c87
    QUALNAME = 'statsGroupTopAdmin'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('deleted', 'deleted', 'int'),
        ('kicked', 'kicked', 'int'),
        ('banned', 'banned', 'int'),
    )

    def __init__(self, user_id: int, deleted: int, kicked: int, banned: int):
        self.user_id = user_id
        self.deleted = deleted
        self.kicked = kicked
        self.banned = banned


@register
class StatsGroupTopInviter(TLObject):
    """
    TL: statsGroupTopInviter  (0x535f779d)
    Type: StatsGroupTopInviter

    user_id: long
    invitations: int
    """
    CONSTRUCTOR_ID = 0x535f779d
    QUALNAME = 'statsGroupTopInviter'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('invitations', 'invitations', 'int'),
    )

    def __init__(self, user_id: int, invitations: int):
        self.user_id = user_id
        self.invitations = invitations


@register
class GlobalPrivacySettings(TLObject):
    """
    TL: globalPrivacySettings  (0xbea2f424)
    Type: GlobalPrivacySettings

    archive_and_mute_new_noncontact_peers: flags.0?Bool
    """
    CONSTRUCTOR_ID = 0xbea2f424
    QUALNAME = 'globalPrivacySettings'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('archive_and_mute_new_noncontact_peers', 'archive_and_mute_new_noncontact_peers', 'flags.0?Bool'),
    )

    def __init__(self, archive_and_mute_new_noncontact_peers: bool = None):
        self.archive_and_mute_new_noncontact_peers = archive_and_mute_new_noncontact_peers


@register
class MessageViews(TLObject):
    """
    TL: messageViews  (0x455b853d)
    Type: MessageViews

    views: flags.0?int
    forwards: flags.1?int
    replies: flags.2?MessageReplies
    """
    CONSTRUCTOR_ID = 0x455b853d
    QUALNAME = 'messageViews'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('views', 'views', 'flags.0?int'),
        ('forwards', 'forwards', 'flags.1?int'),
        ('replies', 'replies', 'flags.2?MessageReplies'),
    )

    def __init__(self, views: int = None, forwards: int = None, replies: 'TLObject' = None):
        self.views = views
        self.forwards = forwards
        self.replies = replies


@register
class MessageReplyHeader(TLObject):
    """
    TL: messageReplyHeader  (0xa6d57763)
    Type: MessageReplyHeader

    reply_to_msg_id: int
    reply_to_peer_id: flags.0?Peer
    reply_to_top_id: flags.1?int
    """
    CONSTRUCTOR_ID = 0xa6d57763
    QUALNAME = 'messageReplyHeader'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('reply_to_msg_id', 'reply_to_msg_id', 'int'),
        ('reply_to_peer_id', 'reply_to_peer_id', 'flags.0?Peer'),
        ('reply_to_top_id', 'reply_to_top_id', 'flags.1?int'),
    )

    def __init__(self, reply_to_msg_id: int, reply_to_peer_id: 'TLObject' = None, reply_to_top_id: int = None):
        self.reply_to_msg_id = reply_to_msg_id
        self.reply_to_peer_id = reply_to_peer_id
        self.reply_to_top_id = reply_to_top_id


@register
class MessageReplies(TLObject):
    """
    TL: messageReplies  (0x83d60fc2)
    Type: MessageReplies

    comments: flags.0?true
    replies: int
    replies_pts: int
    recent_repliers: flags.1?Vector<Peer>
    channel_id: flags.0?long
    max_id: flags.2?int
    read_max_id: flags.3?int
    """
    CONSTRUCTOR_ID = 0x83d60fc2
    QUALNAME = 'messageReplies'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('comments', 'comments', 'flags.0?true'),
        ('replies', 'replies', 'int'),
        ('replies_pts', 'replies_pts', 'int'),
        ('recent_repliers', 'recent_repliers', 'flags.1?Vector<Peer>'),
        ('channel_id', 'channel_id', 'flags.0?long'),
        ('max_id', 'max_id', 'flags.2?int'),
        ('read_max_id', 'read_max_id', 'flags.3?int'),
    )

    def __init__(self, replies: int, replies_pts: int, comments: bool = None, recent_repliers: list = None, channel_id: int = None, max_id: int = None, read_max_id: int = None):
        self.comments = comments
        self.replies = replies
        self.replies_pts = replies_pts
        self.recent_repliers = recent_repliers
        self.channel_id = channel_id
        self.max_id = max_id
        self.read_max_id = read_max_id


@register
class PeerBlocked(TLObject):
    """
    TL: peerBlocked  (0xe8fd8014)
    Type: PeerBlocked

    peer_id: Peer
    date: int
    """
    CONSTRUCTOR_ID = 0xe8fd8014
    QUALNAME = 'peerBlocked'
    _PARAMS = (
        ('peer_id', 'peer_id', 'Peer'),
        ('date', 'date', 'int'),
    )

    def __init__(self, peer_id: 'TLObject', date: int):
        self.peer_id = peer_id
        self.date = date


@register
class GroupCallDiscarded(TLObject):
    """
    TL: groupCallDiscarded  (0x7780bcb4)
    Type: GroupCall

    id: long
    access_hash: long
    duration: int
    """
    CONSTRUCTOR_ID = 0x7780bcb4
    QUALNAME = 'groupCallDiscarded'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('duration', 'duration', 'int'),
    )

    def __init__(self, id: int, access_hash: int, duration: int):
        self.id = id
        self.access_hash = access_hash
        self.duration = duration


@register
class GroupCall(TLObject):
    """
    TL: groupCall  (0xd597650c)
    Type: GroupCall

    join_muted: flags.1?true
    can_change_join_muted: flags.2?true
    join_date_asc: flags.6?true
    schedule_start_subscribed: flags.8?true
    can_start_video: flags.9?true
    record_video_active: flags.11?true
    id: long
    access_hash: long
    participants_count: int
    title: flags.3?string
    stream_dc_id: flags.4?int
    record_start_date: flags.5?int
    schedule_date: flags.7?int
    unmuted_video_count: flags.10?int
    unmuted_video_limit: int
    version: int
    """
    CONSTRUCTOR_ID = 0xd597650c
    QUALNAME = 'groupCall'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('join_muted', 'join_muted', 'flags.1?true'),
        ('can_change_join_muted', 'can_change_join_muted', 'flags.2?true'),
        ('join_date_asc', 'join_date_asc', 'flags.6?true'),
        ('schedule_start_subscribed', 'schedule_start_subscribed', 'flags.8?true'),
        ('can_start_video', 'can_start_video', 'flags.9?true'),
        ('record_video_active', 'record_video_active', 'flags.11?true'),
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('participants_count', 'participants_count', 'int'),
        ('title', 'title', 'flags.3?string'),
        ('stream_dc_id', 'stream_dc_id', 'flags.4?int'),
        ('record_start_date', 'record_start_date', 'flags.5?int'),
        ('schedule_date', 'schedule_date', 'flags.7?int'),
        ('unmuted_video_count', 'unmuted_video_count', 'flags.10?int'),
        ('unmuted_video_limit', 'unmuted_video_limit', 'int'),
        ('version', 'version', 'int'),
    )

    def __init__(self, id: int, access_hash: int, participants_count: int, unmuted_video_limit: int, version: int, join_muted: bool = None, can_change_join_muted: bool = None, join_date_asc: bool = None, schedule_start_subscribed: bool = None, can_start_video: bool = None, record_video_active: bool = None, title: str = None, stream_dc_id: int = None, record_start_date: int = None, schedule_date: int = None, unmuted_video_count: int = None):
        self.join_muted = join_muted
        self.can_change_join_muted = can_change_join_muted
        self.join_date_asc = join_date_asc
        self.schedule_start_subscribed = schedule_start_subscribed
        self.can_start_video = can_start_video
        self.record_video_active = record_video_active
        self.id = id
        self.access_hash = access_hash
        self.participants_count = participants_count
        self.title = title
        self.stream_dc_id = stream_dc_id
        self.record_start_date = record_start_date
        self.schedule_date = schedule_date
        self.unmuted_video_count = unmuted_video_count
        self.unmuted_video_limit = unmuted_video_limit
        self.version = version


@register
class InputGroupCall(TLObject):
    """
    TL: inputGroupCall  (0xd8aa840f)
    Type: InputGroupCall

    id: long
    access_hash: long
    """
    CONSTRUCTOR_ID = 0xd8aa840f
    QUALNAME = 'inputGroupCall'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
    )

    def __init__(self, id: int, access_hash: int):
        self.id = id
        self.access_hash = access_hash


@register
class GroupCallParticipant(TLObject):
    """
    TL: groupCallParticipant  (0xeba636fe)
    Type: GroupCallParticipant

    muted: flags.0?true
    left: flags.1?true
    can_self_unmute: flags.2?true
    just_joined: flags.4?true
    versioned: flags.5?true
    min: flags.8?true
    muted_by_you: flags.9?true
    volume_by_admin: flags.10?true
    is_self: flags.12?true
    video_joined: flags.15?true
    peer: Peer
    date: int
    active_date: flags.3?int
    source: int
    volume: flags.7?int
    about: flags.11?string
    raise_hand_rating: flags.13?long
    video: flags.6?GroupCallParticipantVideo
    presentation: flags.14?GroupCallParticipantVideo
    """
    CONSTRUCTOR_ID = 0xeba636fe
    QUALNAME = 'groupCallParticipant'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('muted', 'muted', 'flags.0?true'),
        ('left', 'left', 'flags.1?true'),
        ('can_self_unmute', 'can_self_unmute', 'flags.2?true'),
        ('just_joined', 'just_joined', 'flags.4?true'),
        ('versioned', 'versioned', 'flags.5?true'),
        ('min', 'min', 'flags.8?true'),
        ('muted_by_you', 'muted_by_you', 'flags.9?true'),
        ('volume_by_admin', 'volume_by_admin', 'flags.10?true'),
        ('is_self', 'self', 'flags.12?true'),
        ('video_joined', 'video_joined', 'flags.15?true'),
        ('peer', 'peer', 'Peer'),
        ('date', 'date', 'int'),
        ('active_date', 'active_date', 'flags.3?int'),
        ('source', 'source', 'int'),
        ('volume', 'volume', 'flags.7?int'),
        ('about', 'about', 'flags.11?string'),
        ('raise_hand_rating', 'raise_hand_rating', 'flags.13?long'),
        ('video', 'video', 'flags.6?GroupCallParticipantVideo'),
        ('presentation', 'presentation', 'flags.14?GroupCallParticipantVideo'),
    )

    def __init__(self, peer: 'TLObject', date: int, source: int, muted: bool = None, left: bool = None, can_self_unmute: bool = None, just_joined: bool = None, versioned: bool = None, min: bool = None, muted_by_you: bool = None, volume_by_admin: bool = None, is_self: bool = None, video_joined: bool = None, active_date: int = None, volume: int = None, about: str = None, raise_hand_rating: int = None, video: 'TLObject' = None, presentation: 'TLObject' = None):
        self.muted = muted
        self.left = left
        self.can_self_unmute = can_self_unmute
        self.just_joined = just_joined
        self.versioned = versioned
        self.min = min
        self.muted_by_you = muted_by_you
        self.volume_by_admin = volume_by_admin
        self.is_self = is_self
        self.video_joined = video_joined
        self.peer = peer
        self.date = date
        self.active_date = active_date
        self.source = source
        self.volume = volume
        self.about = about
        self.raise_hand_rating = raise_hand_rating
        self.video = video
        self.presentation = presentation


@register
class InlineQueryPeerTypeSameBotPM(TLObject):
    """
    TL: inlineQueryPeerTypeSameBotPM  (0x3081ed9d)
    Type: InlineQueryPeerType
    """
    CONSTRUCTOR_ID = 0x3081ed9d
    QUALNAME = 'inlineQueryPeerTypeSameBotPM'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InlineQueryPeerTypePM(TLObject):
    """
    TL: inlineQueryPeerTypePM  (0x833c0fac)
    Type: InlineQueryPeerType
    """
    CONSTRUCTOR_ID = 0x833c0fac
    QUALNAME = 'inlineQueryPeerTypePM'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InlineQueryPeerTypeChat(TLObject):
    """
    TL: inlineQueryPeerTypeChat  (0xd766c50a)
    Type: InlineQueryPeerType
    """
    CONSTRUCTOR_ID = 0xd766c50a
    QUALNAME = 'inlineQueryPeerTypeChat'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InlineQueryPeerTypeMegagroup(TLObject):
    """
    TL: inlineQueryPeerTypeMegagroup  (0x5ec4be43)
    Type: InlineQueryPeerType
    """
    CONSTRUCTOR_ID = 0x5ec4be43
    QUALNAME = 'inlineQueryPeerTypeMegagroup'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InlineQueryPeerTypeBroadcast(TLObject):
    """
    TL: inlineQueryPeerTypeBroadcast  (0x6334ee9a)
    Type: InlineQueryPeerType
    """
    CONSTRUCTOR_ID = 0x6334ee9a
    QUALNAME = 'inlineQueryPeerTypeBroadcast'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class ChatInviteImporter(TLObject):
    """
    TL: chatInviteImporter  (0x0b5cd5f4)
    Type: ChatInviteImporter

    user_id: long
    date: int
    """
    CONSTRUCTOR_ID = 0x0b5cd5f4
    QUALNAME = 'chatInviteImporter'
    _PARAMS = (
        ('user_id', 'user_id', 'long'),
        ('date', 'date', 'int'),
    )

    def __init__(self, user_id: int, date: int):
        self.user_id = user_id
        self.date = date


@register
class ChatAdminWithInvites(TLObject):
    """
    TL: chatAdminWithInvites  (0xf2ecef23)
    Type: ChatAdminWithInvites

    admin_id: long
    invites_count: int
    revoked_invites_count: int
    """
    CONSTRUCTOR_ID = 0xf2ecef23
    QUALNAME = 'chatAdminWithInvites'
    _PARAMS = (
        ('admin_id', 'admin_id', 'long'),
        ('invites_count', 'invites_count', 'int'),
        ('revoked_invites_count', 'revoked_invites_count', 'int'),
    )

    def __init__(self, admin_id: int, invites_count: int, revoked_invites_count: int):
        self.admin_id = admin_id
        self.invites_count = invites_count
        self.revoked_invites_count = revoked_invites_count


@register
class GroupCallParticipantVideoSourceGroup(TLObject):
    """
    TL: groupCallParticipantVideoSourceGroup  (0xdcb118b7)
    Type: GroupCallParticipantVideoSourceGroup

    semantics: string
    sources: Vector<int>
    """
    CONSTRUCTOR_ID = 0xdcb118b7
    QUALNAME = 'groupCallParticipantVideoSourceGroup'
    _PARAMS = (
        ('semantics', 'semantics', 'string'),
        ('sources', 'sources', 'Vector<int>'),
    )

    def __init__(self, semantics: str, sources: list):
        self.semantics = semantics
        self.sources = sources


@register
class GroupCallParticipantVideo(TLObject):
    """
    TL: groupCallParticipantVideo  (0x67753ac8)
    Type: GroupCallParticipantVideo

    paused: flags.0?true
    endpoint: string
    source_groups: Vector<GroupCallParticipantVideoSourceGroup>
    audio_source: flags.1?int
    """
    CONSTRUCTOR_ID = 0x67753ac8
    QUALNAME = 'groupCallParticipantVideo'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('paused', 'paused', 'flags.0?true'),
        ('endpoint', 'endpoint', 'string'),
        ('source_groups', 'source_groups', 'Vector<GroupCallParticipantVideoSourceGroup>'),
        ('audio_source', 'audio_source', 'flags.1?int'),
    )

    def __init__(self, endpoint: str, source_groups: list, paused: bool = None, audio_source: int = None):
        self.paused = paused
        self.endpoint = endpoint
        self.source_groups = source_groups
        self.audio_source = audio_source


@register
class BotCommandScopeDefault(TLObject):
    """
    TL: botCommandScopeDefault  (0x2f6cb2ab)
    Type: BotCommandScope
    """
    CONSTRUCTOR_ID = 0x2f6cb2ab
    QUALNAME = 'botCommandScopeDefault'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class BotCommandScopeUsers(TLObject):
    """
    TL: botCommandScopeUsers  (0x3c4f04d8)
    Type: BotCommandScope
    """
    CONSTRUCTOR_ID = 0x3c4f04d8
    QUALNAME = 'botCommandScopeUsers'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class BotCommandScopeChats(TLObject):
    """
    TL: botCommandScopeChats  (0x6fe1a881)
    Type: BotCommandScope
    """
    CONSTRUCTOR_ID = 0x6fe1a881
    QUALNAME = 'botCommandScopeChats'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class BotCommandScopeChatAdmins(TLObject):
    """
    TL: botCommandScopeChatAdmins  (0xb9aa606a)
    Type: BotCommandScope
    """
    CONSTRUCTOR_ID = 0xb9aa606a
    QUALNAME = 'botCommandScopeChatAdmins'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class BotCommandScopePeer(TLObject):
    """
    TL: botCommandScopePeer  (0xdb9d897d)
    Type: BotCommandScope

    peer: InputPeer
    """
    CONSTRUCTOR_ID = 0xdb9d897d
    QUALNAME = 'botCommandScopePeer'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
    )

    def __init__(self, peer: 'TLObject'):
        self.peer = peer


@register
class BotCommandScopePeerAdmins(TLObject):
    """
    TL: botCommandScopePeerAdmins  (0x3fd863d1)
    Type: BotCommandScope

    peer: InputPeer
    """
    CONSTRUCTOR_ID = 0x3fd863d1
    QUALNAME = 'botCommandScopePeerAdmins'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
    )

    def __init__(self, peer: 'TLObject'):
        self.peer = peer


@register
class BotCommandScopePeerUser(TLObject):
    """
    TL: botCommandScopePeerUser  (0x0a1321f3)
    Type: BotCommandScope

    peer: InputPeer
    user_id: InputUser
    """
    CONSTRUCTOR_ID = 0x0a1321f3
    QUALNAME = 'botCommandScopePeerUser'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
        ('user_id', 'user_id', 'InputUser'),
    )

    def __init__(self, peer: 'TLObject', user_id: 'TLObject'):
        self.peer = peer
        self.user_id = user_id


@register
class ChatTheme(TLObject):
    """
    TL: chatTheme  (0xed0b5c33)
    Type: ChatTheme

    emoticon: string
    theme: Theme
    dark_theme: Theme
    """
    CONSTRUCTOR_ID = 0xed0b5c33
    QUALNAME = 'chatTheme'
    _PARAMS = (
        ('emoticon', 'emoticon', 'string'),
        ('theme', 'theme', 'Theme'),
        ('dark_theme', 'dark_theme', 'Theme'),
    )

    def __init__(self, emoticon: str, theme: 'TLObject', dark_theme: 'TLObject'):
        self.emoticon = emoticon
        self.theme = theme
        self.dark_theme = dark_theme


@register
class SponsoredMessage(TLObject):
    """
    TL: sponsoredMessage  (0x2a3c381f)
    Type: SponsoredMessage

    random_id: bytes
    from_id: Peer
    start_param: flags.0?string
    message: string
    entities: flags.1?Vector<MessageEntity>
    """
    CONSTRUCTOR_ID = 0x2a3c381f
    QUALNAME = 'sponsoredMessage'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('random_id', 'random_id', 'bytes'),
        ('from_id', 'from_id', 'Peer'),
        ('start_param', 'start_param', 'flags.0?string'),
        ('message', 'message', 'string'),
        ('entities', 'entities', 'flags.1?Vector<MessageEntity>'),
    )

    def __init__(self, random_id: bytes, from_id: 'TLObject', message: str, start_param: str = None, entities: list = None):
        self.random_id = random_id
        self.from_id = from_id
        self.start_param = start_param
        self.message = message
        self.entities = entities


@register
class EitaaObject(TLObject):
    """
    TL: eitaaObject  (0x7abe77ed)
    Type: EitaaObject

    token: string
    imei: string
    packed_data: bytes
    layer: int
    flags: int
    """
    CONSTRUCTOR_ID = 0x7abe77ed
    QUALNAME = 'eitaaObject'
    _PARAMS = (
        ('token', 'token', 'string'),
        ('imei', 'imei', 'string'),
        ('packed_data', 'packed_data', 'bytes'),
        ('layer', 'layer', 'int'),
        ('flags', 'flags', 'int'),
    )

    def __init__(self, token: str, imei: str, packed_data: bytes, layer: int, flags: int):
        self.token = token
        self.imei = imei
        self.packed_data = packed_data
        self.layer = layer
        self.flags = flags


@register
class EitaaIosObject(TLObject):
    """
    TL: eitaaIosObject  (0x71c2d22c)
    Type: EitaaIosObject

    token: string
    imei: string
    packed_data: bytes
    layer: int
    build_version: int
    """
    CONSTRUCTOR_ID = 0x71c2d22c
    QUALNAME = 'eitaaIosObject'
    _PARAMS = (
        ('token', 'token', 'string'),
        ('imei', 'imei', 'string'),
        ('flags', 'flags', FLAGS_MARK),
        ('packed_data', 'packed_data', 'bytes'),
        ('layer', 'layer', 'int'),
        ('build_version', 'build_version', 'int'),
    )

    def __init__(self, token: str, imei: str, packed_data: bytes, layer: int, build_version: int):
        self.token = token
        self.imei = imei
        self.packed_data = packed_data
        self.layer = layer
        self.build_version = build_version


@register
class LiveGetMedia(TLObject):
    """
    TL: liveGetMedia  (0x4731a7ba)
    Type: LiveGetMedia

    flags: int
    id: long
    access_hash: long
    """
    CONSTRUCTOR_ID = 0x4731a7ba
    QUALNAME = 'liveGetMedia'
    _PARAMS = (
        ('flags', 'flags', 'int'),
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
    )

    def __init__(self, flags: int, id: int, access_hash: int):
        self.flags = flags
        self.id = id
        self.access_hash = access_hash


@register
class AltChatPhoto(TLObject):
    """
    TL: chatPhoto  (0x6153276a)
    Type: ChatPhoto

    photo_small: FileLocation
    photo_big: FileLocation
    """
    CONSTRUCTOR_ID = 0x6153276a
    QUALNAME = 'chatPhoto'
    _PARAMS = (
        ('photo_small', 'photo_small', 'FileLocation'),
        ('photo_big', 'photo_big', 'FileLocation'),
    )

    def __init__(self, photo_small: 'TLObject', photo_big: 'TLObject'):
        self.photo_small = photo_small
        self.photo_big = photo_big


@register
class FileLocationToBeDeprecated(TLObject):
    """
    TL: fileLocationToBeDeprecated  (0xbc7fc6cd)
    Type: FileLocation

    volume_id: long
    local_id: int
    """
    CONSTRUCTOR_ID = 0xbc7fc6cd
    QUALNAME = 'fileLocationToBeDeprecated'
    _PARAMS = (
        ('volume_id', 'volume_id', 'long'),
        ('local_id', 'local_id', 'int'),
    )

    def __init__(self, volume_id: int, local_id: int):
        self.volume_id = volume_id
        self.local_id = local_id


@register
class FileLocation(TLObject):
    """
    TL: fileLocation  (0x53d69076)
    Type: FileLocation

    dc_id: int
    volume_id: long
    local_id: int
    secret: long
    """
    CONSTRUCTOR_ID = 0x53d69076
    QUALNAME = 'fileLocation'
    _PARAMS = (
        ('dc_id', 'dc_id', 'int'),
        ('volume_id', 'volume_id', 'long'),
        ('local_id', 'local_id', 'int'),
        ('secret', 'secret', 'long'),
    )

    def __init__(self, dc_id: int, volume_id: int, local_id: int, secret: int):
        self.dc_id = dc_id
        self.volume_id = volume_id
        self.local_id = local_id
        self.secret = secret


@register
class AltPhotoCachedSize(TLObject):
    """
    TL: photoCachedSize  (0xe9a734fa)
    Type: PhotoSize

    type: string
    location: FileLocation
    w: int
    h: int
    bytes: bytes
    """
    CONSTRUCTOR_ID = 0xe9a734fa
    QUALNAME = 'photoCachedSize'
    _PARAMS = (
        ('type', 'type', 'string'),
        ('location', 'location', 'FileLocation'),
        ('w', 'w', 'int'),
        ('h', 'h', 'int'),
        ('bytes', 'bytes', 'bytes'),
    )

    def __init__(self, type: str, location: 'TLObject', w: int, h: int, bytes: bytes):
        self.type = type
        self.location = location
        self.w = w
        self.h = h
        self.bytes = bytes


@register
class AltPhotoSize(TLObject):
    """
    TL: photoSize  (0x77bfb61b)
    Type: PhotoSize

    type: string
    location: FileLocation
    w: int
    h: int
    size: int
    """
    CONSTRUCTOR_ID = 0x77bfb61b
    QUALNAME = 'photoSize'
    _PARAMS = (
        ('type', 'type', 'string'),
        ('location', 'location', 'FileLocation'),
        ('w', 'w', 'int'),
        ('h', 'h', 'int'),
        ('size', 'size', 'int'),
    )

    def __init__(self, type: str, location: 'TLObject', w: int, h: int, size: int):
        self.type = type
        self.location = location
        self.w = w
        self.h = h
        self.size = size


@register
class MessageMediaLiveStream(TLObject):
    """
    TL: messageMediaLiveStream  (0xcbf43926)
    Type: MessageMedia

    from_self: flags.1?true
    id: long
    access_hash: long
    total_viewers: flags.0?int
    state: LiveStreamState
    thumbs: flags.2?Vector<PhotoSize>
    """
    CONSTRUCTOR_ID = 0xcbf43926
    QUALNAME = 'messageMediaLiveStream'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('from_self', 'from_self', 'flags.1?true'),
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('total_viewers', 'total_viewers', 'flags.0?int'),
        ('state', 'state', 'LiveStreamState'),
        ('thumbs', 'thumbs', 'flags.2?Vector<PhotoSize>'),
    )

    def __init__(self, id: int, access_hash: int, state: 'TLObject', from_self: bool = None, total_viewers: int = None, thumbs: list = None):
        self.from_self = from_self
        self.id = id
        self.access_hash = access_hash
        self.total_viewers = total_viewers
        self.state = state
        self.thumbs = thumbs


@register
class LiveStreamStateInit(TLObject):
    """
    TL: liveStreamStateInit  (0xb4b1559e)
    Type: LiveStreamState
    """
    CONSTRUCTOR_ID = 0xb4b1559e
    QUALNAME = 'liveStreamStateInit'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class LiveStreamStateBroadcasting(TLObject):
    """
    TL: liveStreamStateBroadcasting  (0xbb5b5df5)
    Type: LiveStreamState

    paused: flags.0?true
    live_stream: LiveStream
    """
    CONSTRUCTOR_ID = 0xbb5b5df5
    QUALNAME = 'liveStreamStateBroadcasting'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('paused', 'paused', 'flags.0?true'),
        ('live_stream', 'liveStream', 'LiveStream'),
    )

    def __init__(self, live_stream: 'TLObject', paused: bool = None):
        self.paused = paused
        self.live_stream = live_stream


@register
class LiveStreamStateEnded(TLObject):
    """
    TL: liveStreamStateEnded  (0xb84d15ab)
    Type: LiveStreamState

    duration: int
    expire_date: flags.0?int
    archive_link: flags.0?string
    """
    CONSTRUCTOR_ID = 0xb84d15ab
    QUALNAME = 'liveStreamStateEnded'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('duration', 'duration', 'int'),
        ('expire_date', 'expire_date', 'flags.0?int'),
        ('archive_link', 'archive_link', 'flags.0?string'),
    )

    def __init__(self, duration: int, expire_date: int = None, archive_link: str = None):
        self.duration = duration
        self.expire_date = expire_date
        self.archive_link = archive_link


@register
class LiveStreamStateEnded2(TLObject):
    """
    TL: liveStreamStateEnded2  (0xfcd0c1ae)
    Type: LiveStreamState

    duration: int
    expire_date: flags.0?int
    archive_link: flags.0?string
    archive_size: flags.0?int
    """
    CONSTRUCTOR_ID = 0xfcd0c1ae
    QUALNAME = 'liveStreamStateEnded2'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('duration', 'duration', 'int'),
        ('expire_date', 'expire_date', 'flags.0?int'),
        ('archive_link', 'archive_link', 'flags.0?string'),
        ('archive_size', 'archive_size', 'flags.0?int'),
    )

    def __init__(self, duration: int, expire_date: int = None, archive_link: str = None, archive_size: int = None):
        self.duration = duration
        self.expire_date = expire_date
        self.archive_link = archive_link
        self.archive_size = archive_size


@register
class LiveStream(TLObject):
    """
    TL: liveStream  (0x2da75aab)
    Type: LiveStream

    read_link: flags.0?string
    write_link: flags.1?string
    start_date: int
    """
    CONSTRUCTOR_ID = 0x2da75aab
    QUALNAME = 'liveStream'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('read_link', 'read_link', 'flags.0?string'),
        ('write_link', 'write_link', 'flags.1?string'),
        ('start_date', 'start_date', 'int'),
    )

    def __init__(self, start_date: int, read_link: str = None, write_link: str = None):
        self.read_link = read_link
        self.write_link = write_link
        self.start_date = start_date


@register
class LiveGetParticipants(TLObject):
    """
    TL: liveGetParticipants  (0x884b9fa9)
    Type: LiveGetParticipants

    id: long
    access_hash: long
    """
    CONSTRUCTOR_ID = 0x884b9fa9
    QUALNAME = 'liveGetParticipants'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
    )

    def __init__(self, id: int, access_hash: int):
        self.id = id
        self.access_hash = access_hash


@register
class LiveParticipants(TLObject):
    """
    TL: liveParticipants  (0xf2e98400)
    Type: LiveParticipants

    users: Vector<User>
    """
    CONSTRUCTOR_ID = 0xf2e98400
    QUALNAME = 'liveParticipants'
    _PARAMS = (
        ('users', 'users', 'Vector<User>'),
    )

    def __init__(self, users: list):
        self.users = users


@register
class AdsInputAdsLocationRecommend(TLObject):
    """
    TL: adsInputAdsLocationRecommend  (0x92f5fcbb)
    Type: AdsLocation
    """
    CONSTRUCTOR_ID = 0x92f5fcbb
    QUALNAME = 'adsInputAdsLocationRecommend'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class AdsInputAdsLocationChatMembers(TLObject):
    """
    TL: adsInputAdsLocationChatMembers  (0xebcdc243)
    Type: AdsLocation

    peer: InputPeer
    """
    CONSTRUCTOR_ID = 0xebcdc243
    QUALNAME = 'adsInputAdsLocationChatMembers'
    _PARAMS = (
        ('peer', 'peer', 'InputPeer'),
    )

    def __init__(self, peer: 'TLObject'):
        self.peer = peer


@register
class AdsInputAdsLocationContacts(TLObject):
    """
    TL: adsInputAdsLocationContacts  (0xe7405643)
    Type: AdsLocation
    """
    CONSTRUCTOR_ID = 0xe7405643
    QUALNAME = 'adsInputAdsLocationContacts'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class AdsInputAdsLocationTrends(TLObject):
    """
    TL: adsInputAdsLocationTrends  (0x5cda5250)
    Type: AdsLocation

    group_title: string
    """
    CONSTRUCTOR_ID = 0x5cda5250
    QUALNAME = 'adsInputAdsLocationTrends'
    _PARAMS = (
        ('group_title', 'groupTitle', 'string'),
    )

    def __init__(self, group_title: str):
        self.group_title = group_title


@register
class AdsInputAdsLocationDialog(TLObject):
    """
    TL: adsInputAdsLocationDialog  (0x12beb833)
    Type: AdsLocation
    """
    CONSTRUCTOR_ID = 0x12beb833
    QUALNAME = 'adsInputAdsLocationDialog'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class StatAd(TLObject):
    """
    TL: statAd  (0x9f0bbef0)
    Type: StatAd

    id: int
    ads_location: AdsLocation
    """
    CONSTRUCTOR_ID = 0x9f0bbef0
    QUALNAME = 'statAd'
    _PARAMS = (
        ('id', 'id', 'int'),
        ('ads_location', 'adsLocation', 'AdsLocation'),
    )

    def __init__(self, id: int, ads_location: 'TLObject'):
        self.id = id
        self.ads_location = ads_location


@register
class EitaaAppInfo(TLObject):
    """
    TL: eitaaAppInfo  (0x61796de9)
    Type: EitaaAppInfo

    build_version: int
    device_model: string
    system_version: string
    app_version: string
    lang_code: string
    sign: string
    """
    CONSTRUCTOR_ID = 0x61796de9
    QUALNAME = 'eitaaAppInfo'
    _PARAMS = (
        ('build_version', 'build_version', 'int'),
        ('device_model', 'device_model', 'string'),
        ('system_version', 'system_version', 'string'),
        ('app_version', 'app_version', 'string'),
        ('lang_code', 'lang_code', 'string'),
        ('sign', 'sign', 'string'),
    )

    def __init__(self, build_version: int, device_model: str, system_version: str, app_version: str, lang_code: str, sign: str):
        self.build_version = build_version
        self.device_model = device_model
        self.system_version = system_version
        self.app_version = app_version
        self.lang_code = lang_code
        self.sign = sign


@register
class UserPayHash(TLObject):
    """
    TL: userPayHash  (0xbeafdead)
    Type: UserPayHash

    flag: int
    hash: string
    """
    CONSTRUCTOR_ID = 0xbeafdead
    QUALNAME = 'userPayHash'
    _PARAMS = (
        ('flag', 'flag', 'int'),
        ('hash', 'hash', 'string'),
    )

    def __init__(self, flag: int, hash: str):
        self.flag = flag
        self.hash = hash


@register
class InputAuthHashLocation(TLObject):
    """
    TL: inputAuthHashLocation  (0x09a5282e)
    Type: InputAuthHash

    peer: flags.0?Peer
    msg_id: flags.1?int
    phone: flags.2?string
    """
    CONSTRUCTOR_ID = 0x09a5282e
    QUALNAME = 'inputAuthHashLocation'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('peer', 'peer', 'flags.0?Peer'),
        ('msg_id', 'msg_id', 'flags.1?int'),
        ('phone', 'phone', 'flags.2?string'),
    )

    def __init__(self, peer: 'TLObject' = None, msg_id: int = None, phone: str = None):
        self.peer = peer
        self.msg_id = msg_id
        self.phone = phone


@register
class InputAuthHashTrend(TLObject):
    """
    TL: inputAuthHashTrend  (0xc099a042)
    Type: InputAuthHash
    """
    CONSTRUCTOR_ID = 0xc099a042
    QUALNAME = 'inputAuthHashTrend'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputAuthHashAppCenter(TLObject):
    """
    TL: inputAuthHashAppCenter  (0xcb80a215)
    Type: InputAuthHash
    """
    CONSTRUCTOR_ID = 0xcb80a215
    QUALNAME = 'inputAuthHashAppCenter'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class InputAuthHashExplore(TLObject):
    """
    TL: inputAuthHashExplore  (0x1bff592e)
    Type: InputAuthHash

    channels_id: flags.0?Vector<long>
    """
    CONSTRUCTOR_ID = 0x1bff592e
    QUALNAME = 'inputAuthHashExplore'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('channels_id', 'channels_id', 'flags.0?Vector<long>'),
    )

    def __init__(self, channels_id: list = None):
        self.channels_id = channels_id


@register
class InputAuthHashPay(TLObject):
    """
    TL: inputAuthHashPay  (0x028c73f7)
    Type: InputAuthHash

    flags: int
    peer: Peer
    msg_id: int
    """
    CONSTRUCTOR_ID = 0x028c73f7
    QUALNAME = 'inputAuthHashPay'
    _PARAMS = (
        ('flags', 'flags', 'int'),
        ('peer', 'peer', 'Peer'),
        ('msg_id', 'msg_id', 'int'),
    )

    def __init__(self, flags: int, peer: 'TLObject', msg_id: int):
        self.flags = flags
        self.peer = peer
        self.msg_id = msg_id


@register
class LatestBuildVersion(TLObject):
    """
    TL: latestBuildVersion  (0xf3dbfae5)
    Type: LatestBuildVersion

    build_version: int
    """
    CONSTRUCTOR_ID = 0xf3dbfae5
    QUALNAME = 'latestBuildVersion'
    _PARAMS = (
        ('build_version', 'build_version', 'int'),
    )

    def __init__(self, build_version: int):
        self.build_version = build_version


@register
class InputUniversalReportReason(TLObject):
    """
    TL: inputUniversalReportReason  (0xda5ac5dd)
    Type: ReportReason

    id: int
    text: flags.0?string
    """
    CONSTRUCTOR_ID = 0xda5ac5dd
    QUALNAME = 'inputUniversalReportReason'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('id', 'id', 'int'),
        ('text', 'text', 'flags.0?string'),
    )

    def __init__(self, id: int, text: str = None):
        self.id = id
        self.text = text


@register
class AdsOpenLinkAction(TLObject):
    """
    TL: adsOpenLinkAction  (0xca61cafa)
    Type: AdsClickAction

    link: string
    """
    CONSTRUCTOR_ID = 0xca61cafa
    QUALNAME = 'adsOpenLinkAction'
    _PARAMS = (
        ('link', 'link', 'string'),
    )

    def __init__(self, link: str):
        self.link = link


@register
class AdsOpenExternalLinkAction(TLObject):
    """
    TL: adsOpenExternalLinkAction  (0x9cf48d8b)
    Type: AdsClickAction

    link: string
    """
    CONSTRUCTOR_ID = 0x9cf48d8b
    QUALNAME = 'adsOpenExternalLinkAction'
    _PARAMS = (
        ('link', 'link', 'string'),
    )

    def __init__(self, link: str):
        self.link = link


@register
class AdsIntentAction(TLObject):
    """
    TL: adsIntentAction  (0x093ea277)
    Type: AdsClickAction

    uri: string
    """
    CONSTRUCTOR_ID = 0x093ea277
    QUALNAME = 'adsIntentAction'
    _PARAMS = (
        ('uri', 'uri', 'string'),
    )

    def __init__(self, uri: str):
        self.uri = uri


@register
class AdsAdPack(TLObject):
    """
    TL: adsAdPack  (0xdf804eba)
    Type: AdsAdPack

    title: string
    ads: Vector<AdsAd>
    """
    CONSTRUCTOR_ID = 0xdf804eba
    QUALNAME = 'adsAdPack'
    _PARAMS = (
        ('title', 'title', 'string'),
        ('ads', 'ads', 'Vector<AdsAd>'),
    )

    def __init__(self, title: str, ads: list):
        self.title = title
        self.ads = ads


@register
class AdsSimpleAd(TLObject):
    """
    TL: adsSimpleAd  (0x927a9d63)
    Type: AdsAd

    id: int
    title: flags.0?string
    photos: flags.1?Vector<PhotoSize>
    action: flags.2?AdsClickAction
    highlight: flags.3?true
    idel_time: flags.4?int
    ttl: flags.4?int
    """
    CONSTRUCTOR_ID = 0x927a9d63
    QUALNAME = 'adsSimpleAd'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('id', 'id', 'int'),
        ('title', 'title', 'flags.0?string'),
        ('photos', 'photos', 'flags.1?Vector<PhotoSize>'),
        ('action', 'action', 'flags.2?AdsClickAction'),
        ('highlight', 'highlight', 'flags.3?true'),
        ('idel_time', 'idel_time', 'flags.4?int'),
        ('ttl', 'ttl', 'flags.4?int'),
    )

    def __init__(self, id: int, title: str = None, photos: list = None, action: 'TLObject' = None, highlight: bool = None, idel_time: int = None, ttl: int = None):
        self.id = id
        self.title = title
        self.photos = photos
        self.action = action
        self.highlight = highlight
        self.idel_time = idel_time
        self.ttl = ttl


@register
class AdsDialogAd(TLObject):
    """
    TL: adsDialogAd  (0x3067051e)
    Type: AdsAd

    pinned_background: flags.2?true
    muted: flags.3?true
    verified: flags.4?true
    expire: int
    type: int
    id: int
    action: AdsClickAction
    title: string
    badge: string
    message: string
    thumbs: Vector<PhotoSize>
    unread_count: int
    """
    CONSTRUCTOR_ID = 0x3067051e
    QUALNAME = 'adsDialogAd'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('pinned_background', 'pinnedBackground', 'flags.2?true'),
        ('muted', 'muted', 'flags.3?true'),
        ('verified', 'verified', 'flags.4?true'),
        ('expire', 'expire', 'int'),
        ('type', 'type', 'int'),
        ('id', 'id', 'int'),
        ('action', 'action', 'AdsClickAction'),
        ('title', 'title', 'string'),
        ('badge', 'badge', 'string'),
        ('message', 'message', 'string'),
        ('thumbs', 'thumbs', 'Vector<PhotoSize>'),
        ('unread_count', 'unreadCount', 'int'),
    )

    def __init__(self, expire: int, type: int, id: int, action: 'TLObject', title: str, badge: str, message: str, thumbs: list, unread_count: int, pinned_background: bool = None, muted: bool = None, verified: bool = None):
        self.pinned_background = pinned_background
        self.muted = muted
        self.verified = verified
        self.expire = expire
        self.type = type
        self.id = id
        self.action = action
        self.title = title
        self.badge = badge
        self.message = message
        self.thumbs = thumbs
        self.unread_count = unread_count


@register
class AdsEmptyAd(TLObject):
    """
    TL: adsEmptyAd  (0xb82a87ec)
    Type: AdsAd

    expires: int
    """
    CONSTRUCTOR_ID = 0xb82a87ec
    QUALNAME = 'adsEmptyAd'
    _PARAMS = (
        ('expires', 'expires', 'int'),
    )

    def __init__(self, expires: int):
        self.expires = expires


@register
class InputBotAppID(TLObject):
    """
    TL: inputBotAppID  (0xa920bd7a)
    Type: InputBotApp

    id: long
    access_hash: long
    """
    CONSTRUCTOR_ID = 0xa920bd7a
    QUALNAME = 'inputBotAppID'
    _PARAMS = (
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
    )

    def __init__(self, id: int, access_hash: int):
        self.id = id
        self.access_hash = access_hash


@register
class InputBotAppShortName(TLObject):
    """
    TL: inputBotAppShortName  (0x908c0407)
    Type: InputBotApp

    bot_id: InputUser
    short_name: string
    """
    CONSTRUCTOR_ID = 0x908c0407
    QUALNAME = 'inputBotAppShortName'
    _PARAMS = (
        ('bot_id', 'bot_id', 'InputUser'),
        ('short_name', 'short_name', 'string'),
    )

    def __init__(self, bot_id: 'TLObject', short_name: str):
        self.bot_id = bot_id
        self.short_name = short_name


@register
class BotAppNotModified(TLObject):
    """
    TL: botAppNotModified  (0x5da674b7)
    Type: BotApp
    """
    CONSTRUCTOR_ID = 0x5da674b7
    QUALNAME = 'botAppNotModified'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class BotApp(TLObject):
    """
    TL: botApp  (0x95fcd1d6)
    Type: BotApp

    id: long
    access_hash: long
    short_name: string
    title: string
    description: string
    photo: Photo
    document: flags.0?Document
    hash: long
    """
    CONSTRUCTOR_ID = 0x95fcd1d6
    QUALNAME = 'botApp'
    _PARAMS = (
        ('flags', 'flags', FLAGS_MARK),
        ('id', 'id', 'long'),
        ('access_hash', 'access_hash', 'long'),
        ('short_name', 'short_name', 'string'),
        ('title', 'title', 'string'),
        ('description', 'description', 'string'),
        ('photo', 'photo', 'Photo'),
        ('document', 'document', 'flags.0?Document'),
        ('hash', 'hash', 'long'),
    )

    def __init__(self, id: int, access_hash: int, short_name: str, title: str, description: str, photo: 'TLObject', hash: int, document: 'TLObject' = None):
        self.id = id
        self.access_hash = access_hash
        self.short_name = short_name
        self.title = title
        self.description = description
        self.photo = photo
        self.document = document
        self.hash = hash


@register
class ResPQ(TLObject):
    """
    TL: resPQ  (0x05162463)
    Type: ResPQ

    nonce: int128
    server_nonce: int128
    pq: bytes
    server_public_key_fingerprints: Vector<long>
    """
    CONSTRUCTOR_ID = 0x05162463
    QUALNAME = 'resPQ'
    _PARAMS = (
        ('nonce', 'nonce', 'int128'),
        ('server_nonce', 'server_nonce', 'int128'),
        ('pq', 'pq', 'bytes'),
        ('server_public_key_fingerprints', 'server_public_key_fingerprints', 'Vector<long>'),
    )

    def __init__(self, nonce: bytes, server_nonce: bytes, pq: bytes, server_public_key_fingerprints: list):
        self.nonce = nonce
        self.server_nonce = server_nonce
        self.pq = pq
        self.server_public_key_fingerprints = server_public_key_fingerprints


@register
class PQInnerDataDc(TLObject):
    """
    TL: p_q_inner_data_dc  (0xa9f55f95)
    Type: P_Q_inner_data

    pq: bytes
    p: bytes
    q: bytes
    nonce: int128
    server_nonce: int128
    new_nonce: int256
    dc: int
    """
    CONSTRUCTOR_ID = 0xa9f55f95
    QUALNAME = 'p_q_inner_data_dc'
    _PARAMS = (
        ('pq', 'pq', 'bytes'),
        ('p', 'p', 'bytes'),
        ('q', 'q', 'bytes'),
        ('nonce', 'nonce', 'int128'),
        ('server_nonce', 'server_nonce', 'int128'),
        ('new_nonce', 'new_nonce', 'int256'),
        ('dc', 'dc', 'int'),
    )

    def __init__(self, pq: bytes, p: bytes, q: bytes, nonce: bytes, server_nonce: bytes, new_nonce: bytes, dc: int):
        self.pq = pq
        self.p = p
        self.q = q
        self.nonce = nonce
        self.server_nonce = server_nonce
        self.new_nonce = new_nonce
        self.dc = dc


@register
class PQInnerDataTempDc(TLObject):
    """
    TL: p_q_inner_data_temp_dc  (0x56fddf88)
    Type: P_Q_inner_data

    pq: bytes
    p: bytes
    q: bytes
    nonce: int128
    server_nonce: int128
    new_nonce: int256
    dc: int
    expires_in: int
    """
    CONSTRUCTOR_ID = 0x56fddf88
    QUALNAME = 'p_q_inner_data_temp_dc'
    _PARAMS = (
        ('pq', 'pq', 'bytes'),
        ('p', 'p', 'bytes'),
        ('q', 'q', 'bytes'),
        ('nonce', 'nonce', 'int128'),
        ('server_nonce', 'server_nonce', 'int128'),
        ('new_nonce', 'new_nonce', 'int256'),
        ('dc', 'dc', 'int'),
        ('expires_in', 'expires_in', 'int'),
    )

    def __init__(self, pq: bytes, p: bytes, q: bytes, nonce: bytes, server_nonce: bytes, new_nonce: bytes, dc: int, expires_in: int):
        self.pq = pq
        self.p = p
        self.q = q
        self.nonce = nonce
        self.server_nonce = server_nonce
        self.new_nonce = new_nonce
        self.dc = dc
        self.expires_in = expires_in


@register
class ServerDHParamsOk(TLObject):
    """
    TL: server_DH_params_ok  (0xd0e8075c)
    Type: Server_DH_Params

    nonce: int128
    server_nonce: int128
    encrypted_answer: bytes
    """
    CONSTRUCTOR_ID = 0xd0e8075c
    QUALNAME = 'server_DH_params_ok'
    _PARAMS = (
        ('nonce', 'nonce', 'int128'),
        ('server_nonce', 'server_nonce', 'int128'),
        ('encrypted_answer', 'encrypted_answer', 'bytes'),
    )

    def __init__(self, nonce: bytes, server_nonce: bytes, encrypted_answer: bytes):
        self.nonce = nonce
        self.server_nonce = server_nonce
        self.encrypted_answer = encrypted_answer


@register
class ServerDHInnerData(TLObject):
    """
    TL: server_DH_inner_data  (0xb5890dba)
    Type: Server_DH_inner_data

    nonce: int128
    server_nonce: int128
    g: int
    dh_prime: bytes
    g_a: bytes
    server_time: int
    """
    CONSTRUCTOR_ID = 0xb5890dba
    QUALNAME = 'server_DH_inner_data'
    _PARAMS = (
        ('nonce', 'nonce', 'int128'),
        ('server_nonce', 'server_nonce', 'int128'),
        ('g', 'g', 'int'),
        ('dh_prime', 'dh_prime', 'bytes'),
        ('g_a', 'g_a', 'bytes'),
        ('server_time', 'server_time', 'int'),
    )

    def __init__(self, nonce: bytes, server_nonce: bytes, g: int, dh_prime: bytes, g_a: bytes, server_time: int):
        self.nonce = nonce
        self.server_nonce = server_nonce
        self.g = g
        self.dh_prime = dh_prime
        self.g_a = g_a
        self.server_time = server_time


@register
class ClientDHInnerData(TLObject):
    """
    TL: client_DH_inner_data  (0x6643b654)
    Type: Client_DH_Inner_Data

    nonce: int128
    server_nonce: int128
    retry_id: long
    g_b: bytes
    """
    CONSTRUCTOR_ID = 0x6643b654
    QUALNAME = 'client_DH_inner_data'
    _PARAMS = (
        ('nonce', 'nonce', 'int128'),
        ('server_nonce', 'server_nonce', 'int128'),
        ('retry_id', 'retry_id', 'long'),
        ('g_b', 'g_b', 'bytes'),
    )

    def __init__(self, nonce: bytes, server_nonce: bytes, retry_id: int, g_b: bytes):
        self.nonce = nonce
        self.server_nonce = server_nonce
        self.retry_id = retry_id
        self.g_b = g_b


@register
class DhGenOk(TLObject):
    """
    TL: dh_gen_ok  (0x3bcbf734)
    Type: Set_client_DH_params_answer

    nonce: int128
    server_nonce: int128
    new_nonce_hash1: int128
    """
    CONSTRUCTOR_ID = 0x3bcbf734
    QUALNAME = 'dh_gen_ok'
    _PARAMS = (
        ('nonce', 'nonce', 'int128'),
        ('server_nonce', 'server_nonce', 'int128'),
        ('new_nonce_hash1', 'new_nonce_hash1', 'int128'),
    )

    def __init__(self, nonce: bytes, server_nonce: bytes, new_nonce_hash1: bytes):
        self.nonce = nonce
        self.server_nonce = server_nonce
        self.new_nonce_hash1 = new_nonce_hash1


@register
class DhGenRetry(TLObject):
    """
    TL: dh_gen_retry  (0x46dc1fb9)
    Type: Set_client_DH_params_answer

    nonce: int128
    server_nonce: int128
    new_nonce_hash2: int128
    """
    CONSTRUCTOR_ID = 0x46dc1fb9
    QUALNAME = 'dh_gen_retry'
    _PARAMS = (
        ('nonce', 'nonce', 'int128'),
        ('server_nonce', 'server_nonce', 'int128'),
        ('new_nonce_hash2', 'new_nonce_hash2', 'int128'),
    )

    def __init__(self, nonce: bytes, server_nonce: bytes, new_nonce_hash2: bytes):
        self.nonce = nonce
        self.server_nonce = server_nonce
        self.new_nonce_hash2 = new_nonce_hash2


@register
class DhGenFail(TLObject):
    """
    TL: dh_gen_fail  (0xa69dae02)
    Type: Set_client_DH_params_answer

    nonce: int128
    server_nonce: int128
    new_nonce_hash3: int128
    """
    CONSTRUCTOR_ID = 0xa69dae02
    QUALNAME = 'dh_gen_fail'
    _PARAMS = (
        ('nonce', 'nonce', 'int128'),
        ('server_nonce', 'server_nonce', 'int128'),
        ('new_nonce_hash3', 'new_nonce_hash3', 'int128'),
    )

    def __init__(self, nonce: bytes, server_nonce: bytes, new_nonce_hash3: bytes):
        self.nonce = nonce
        self.server_nonce = server_nonce
        self.new_nonce_hash3 = new_nonce_hash3


@register
class BindAuthKeyInner(TLObject):
    """
    TL: bind_auth_key_inner  (0x75a3f765)
    Type: BindAuthKeyInner

    nonce: long
    temp_auth_key_id: long
    perm_auth_key_id: long
    temp_session_id: long
    expires_at: int
    """
    CONSTRUCTOR_ID = 0x75a3f765
    QUALNAME = 'bind_auth_key_inner'
    _PARAMS = (
        ('nonce', 'nonce', 'long'),
        ('temp_auth_key_id', 'temp_auth_key_id', 'long'),
        ('perm_auth_key_id', 'perm_auth_key_id', 'long'),
        ('temp_session_id', 'temp_session_id', 'long'),
        ('expires_at', 'expires_at', 'int'),
    )

    def __init__(self, nonce: int, temp_auth_key_id: int, perm_auth_key_id: int, temp_session_id: int, expires_at: int):
        self.nonce = nonce
        self.temp_auth_key_id = temp_auth_key_id
        self.perm_auth_key_id = perm_auth_key_id
        self.temp_session_id = temp_session_id
        self.expires_at = expires_at


@register
class RpcResult(TLObject):
    """
    TL: rpc_result  (0xf35c6d01)
    Type: RpcResult

    req_msg_id: long
    result: Object
    """
    CONSTRUCTOR_ID = 0xf35c6d01
    QUALNAME = 'rpc_result'
    _PARAMS = (
        ('req_msg_id', 'req_msg_id', 'long'),
        ('result', 'result', 'Object'),
    )

    def __init__(self, req_msg_id: int, result: 'TLObject'):
        self.req_msg_id = req_msg_id
        self.result = result


@register
class RpcError(TLObject):
    """
    TL: rpc_error  (0x2144ca19)
    Type: RpcError

    error_code: int
    error_message: string
    """
    CONSTRUCTOR_ID = 0x2144ca19
    QUALNAME = 'rpc_error'
    _PARAMS = (
        ('error_code', 'error_code', 'int'),
        ('error_message', 'error_message', 'string'),
    )

    def __init__(self, error_code: int, error_message: str):
        self.error_code = error_code
        self.error_message = error_message


@register
class RpcAnswerUnknown(TLObject):
    """
    TL: rpc_answer_unknown  (0x5e2ad36e)
    Type: RpcDropAnswer
    """
    CONSTRUCTOR_ID = 0x5e2ad36e
    QUALNAME = 'rpc_answer_unknown'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class RpcAnswerDroppedRunning(TLObject):
    """
    TL: rpc_answer_dropped_running  (0xcd78e586)
    Type: RpcDropAnswer
    """
    CONSTRUCTOR_ID = 0xcd78e586
    QUALNAME = 'rpc_answer_dropped_running'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class RpcAnswerDropped(TLObject):
    """
    TL: rpc_answer_dropped  (0xa43ad8b7)
    Type: RpcDropAnswer

    msg_id: long
    seq_no: int
    bytes: int
    """
    CONSTRUCTOR_ID = 0xa43ad8b7
    QUALNAME = 'rpc_answer_dropped'
    _PARAMS = (
        ('msg_id', 'msg_id', 'long'),
        ('seq_no', 'seq_no', 'int'),
        ('bytes', 'bytes', 'int'),
    )

    def __init__(self, msg_id: int, seq_no: int, bytes: int):
        self.msg_id = msg_id
        self.seq_no = seq_no
        self.bytes = bytes


@register
class FutureSalt(TLObject):
    """
    TL: future_salt  (0x0949d9dc)
    Type: FutureSalt

    valid_since: int
    valid_until: int
    salt: long
    """
    CONSTRUCTOR_ID = 0x0949d9dc
    QUALNAME = 'future_salt'
    _PARAMS = (
        ('valid_since', 'valid_since', 'int'),
        ('valid_until', 'valid_until', 'int'),
        ('salt', 'salt', 'long'),
    )

    def __init__(self, valid_since: int, valid_until: int, salt: int):
        self.valid_since = valid_since
        self.valid_until = valid_until
        self.salt = salt


@register
class FutureSalts(TLObject):
    """
    TL: future_salts  (0xae500895)
    Type: FutureSalts

    req_msg_id: long
    now: int
    salts: vector<future_salt>
    """
    CONSTRUCTOR_ID = 0xae500895
    QUALNAME = 'future_salts'
    _PARAMS = (
        ('req_msg_id', 'req_msg_id', 'long'),
        ('now', 'now', 'int'),
        ('salts', 'salts', 'vector<future_salt>'),
    )

    def __init__(self, req_msg_id: int, now: int, salts: list):
        self.req_msg_id = req_msg_id
        self.now = now
        self.salts = salts


@register
class Pong(TLObject):
    """
    TL: pong  (0x347773c5)
    Type: Pong

    msg_id: long
    ping_id: long
    """
    CONSTRUCTOR_ID = 0x347773c5
    QUALNAME = 'pong'
    _PARAMS = (
        ('msg_id', 'msg_id', 'long'),
        ('ping_id', 'ping_id', 'long'),
    )

    def __init__(self, msg_id: int, ping_id: int):
        self.msg_id = msg_id
        self.ping_id = ping_id


@register
class DestroySessionOk(TLObject):
    """
    TL: destroy_session_ok  (0xe22045fc)
    Type: DestroySessionRes

    session_id: long
    """
    CONSTRUCTOR_ID = 0xe22045fc
    QUALNAME = 'destroy_session_ok'
    _PARAMS = (
        ('session_id', 'session_id', 'long'),
    )

    def __init__(self, session_id: int):
        self.session_id = session_id


@register
class DestroySessionNone(TLObject):
    """
    TL: destroy_session_none  (0x62d350c9)
    Type: DestroySessionRes

    session_id: long
    """
    CONSTRUCTOR_ID = 0x62d350c9
    QUALNAME = 'destroy_session_none'
    _PARAMS = (
        ('session_id', 'session_id', 'long'),
    )

    def __init__(self, session_id: int):
        self.session_id = session_id


@register
class NewSessionCreated(TLObject):
    """
    TL: new_session_created  (0x9ec20908)
    Type: NewSession

    first_msg_id: long
    unique_id: long
    server_salt: long
    """
    CONSTRUCTOR_ID = 0x9ec20908
    QUALNAME = 'new_session_created'
    _PARAMS = (
        ('first_msg_id', 'first_msg_id', 'long'),
        ('unique_id', 'unique_id', 'long'),
        ('server_salt', 'server_salt', 'long'),
    )

    def __init__(self, first_msg_id: int, unique_id: int, server_salt: int):
        self.first_msg_id = first_msg_id
        self.unique_id = unique_id
        self.server_salt = server_salt


@register
class MsgContainer(TLObject):
    """
    TL: msg_container  (0x73f1f8dc)
    Type: MessageContainer

    messages: vector<%Message>
    """
    CONSTRUCTOR_ID = 0x73f1f8dc
    QUALNAME = 'msg_container'
    _PARAMS = (
        ('messages', 'messages', 'vector<%Message>'),
    )

    def __init__(self, messages: list):
        self.messages = messages


@register
class MtMessage(TLObject):
    """
    TL: message  (0x5bb8e511)
    Type: Message

    msg_id: long
    seqno: int
    bytes: int
    body: Object
    """
    CONSTRUCTOR_ID = 0x5bb8e511
    QUALNAME = 'message'
    _PARAMS = (
        ('msg_id', 'msg_id', 'long'),
        ('seqno', 'seqno', 'int'),
        ('bytes', 'bytes', 'int'),
        ('body', 'body', 'Object'),
    )

    def __init__(self, msg_id: int, seqno: int, bytes: int, body: 'TLObject'):
        self.msg_id = msg_id
        self.seqno = seqno
        self.bytes = bytes
        self.body = body


@register
class MsgCopy(TLObject):
    """
    TL: msg_copy  (0xe06046b2)
    Type: MessageCopy

    orig_message: Message
    """
    CONSTRUCTOR_ID = 0xe06046b2
    QUALNAME = 'msg_copy'
    _PARAMS = (
        ('orig_message', 'orig_message', 'Message'),
    )

    def __init__(self, orig_message: 'TLObject'):
        self.orig_message = orig_message


@register
class GzipPacked(TLObject):
    """
    TL: gzip_packed  (0x3072cfa1)
    Type: Object

    packed_data: bytes
    """
    CONSTRUCTOR_ID = 0x3072cfa1
    QUALNAME = 'gzip_packed'
    _PARAMS = (
        ('packed_data', 'packed_data', 'bytes'),
    )

    def __init__(self, packed_data: bytes):
        self.packed_data = packed_data


@register
class MsgsAck(TLObject):
    """
    TL: msgs_ack  (0x62d6b459)
    Type: MsgsAck

    msg_ids: Vector<long>
    """
    CONSTRUCTOR_ID = 0x62d6b459
    QUALNAME = 'msgs_ack'
    _PARAMS = (
        ('msg_ids', 'msg_ids', 'Vector<long>'),
    )

    def __init__(self, msg_ids: list):
        self.msg_ids = msg_ids


@register
class BadMsgNotification(TLObject):
    """
    TL: bad_msg_notification  (0xa7eff811)
    Type: BadMsgNotification

    bad_msg_id: long
    bad_msg_seqno: int
    error_code: int
    """
    CONSTRUCTOR_ID = 0xa7eff811
    QUALNAME = 'bad_msg_notification'
    _PARAMS = (
        ('bad_msg_id', 'bad_msg_id', 'long'),
        ('bad_msg_seqno', 'bad_msg_seqno', 'int'),
        ('error_code', 'error_code', 'int'),
    )

    def __init__(self, bad_msg_id: int, bad_msg_seqno: int, error_code: int):
        self.bad_msg_id = bad_msg_id
        self.bad_msg_seqno = bad_msg_seqno
        self.error_code = error_code


@register
class BadServerSalt(TLObject):
    """
    TL: bad_server_salt  (0xedab447b)
    Type: BadMsgNotification

    bad_msg_id: long
    bad_msg_seqno: int
    error_code: int
    new_server_salt: long
    """
    CONSTRUCTOR_ID = 0xedab447b
    QUALNAME = 'bad_server_salt'
    _PARAMS = (
        ('bad_msg_id', 'bad_msg_id', 'long'),
        ('bad_msg_seqno', 'bad_msg_seqno', 'int'),
        ('error_code', 'error_code', 'int'),
        ('new_server_salt', 'new_server_salt', 'long'),
    )

    def __init__(self, bad_msg_id: int, bad_msg_seqno: int, error_code: int, new_server_salt: int):
        self.bad_msg_id = bad_msg_id
        self.bad_msg_seqno = bad_msg_seqno
        self.error_code = error_code
        self.new_server_salt = new_server_salt


@register
class MsgResendReq(TLObject):
    """
    TL: msg_resend_req  (0x7d861a08)
    Type: MsgResendReq

    msg_ids: Vector<long>
    """
    CONSTRUCTOR_ID = 0x7d861a08
    QUALNAME = 'msg_resend_req'
    _PARAMS = (
        ('msg_ids', 'msg_ids', 'Vector<long>'),
    )

    def __init__(self, msg_ids: list):
        self.msg_ids = msg_ids


@register
class MsgsStateReq(TLObject):
    """
    TL: msgs_state_req  (0xda69fb52)
    Type: MsgsStateReq

    msg_ids: Vector<long>
    """
    CONSTRUCTOR_ID = 0xda69fb52
    QUALNAME = 'msgs_state_req'
    _PARAMS = (
        ('msg_ids', 'msg_ids', 'Vector<long>'),
    )

    def __init__(self, msg_ids: list):
        self.msg_ids = msg_ids


@register
class MsgsStateInfo(TLObject):
    """
    TL: msgs_state_info  (0x04deb57d)
    Type: MsgsStateInfo

    req_msg_id: long
    info: bytes
    """
    CONSTRUCTOR_ID = 0x04deb57d
    QUALNAME = 'msgs_state_info'
    _PARAMS = (
        ('req_msg_id', 'req_msg_id', 'long'),
        ('info', 'info', 'bytes'),
    )

    def __init__(self, req_msg_id: int, info: bytes):
        self.req_msg_id = req_msg_id
        self.info = info


@register
class MsgsAllInfo(TLObject):
    """
    TL: msgs_all_info  (0x8cc0d131)
    Type: MsgsAllInfo

    msg_ids: Vector<long>
    info: bytes
    """
    CONSTRUCTOR_ID = 0x8cc0d131
    QUALNAME = 'msgs_all_info'
    _PARAMS = (
        ('msg_ids', 'msg_ids', 'Vector<long>'),
        ('info', 'info', 'bytes'),
    )

    def __init__(self, msg_ids: list, info: bytes):
        self.msg_ids = msg_ids
        self.info = info


@register
class MsgDetailedInfo(TLObject):
    """
    TL: msg_detailed_info  (0x276d3ec6)
    Type: MsgDetailedInfo

    msg_id: long
    answer_msg_id: long
    bytes: int
    status: int
    """
    CONSTRUCTOR_ID = 0x276d3ec6
    QUALNAME = 'msg_detailed_info'
    _PARAMS = (
        ('msg_id', 'msg_id', 'long'),
        ('answer_msg_id', 'answer_msg_id', 'long'),
        ('bytes', 'bytes', 'int'),
        ('status', 'status', 'int'),
    )

    def __init__(self, msg_id: int, answer_msg_id: int, bytes: int, status: int):
        self.msg_id = msg_id
        self.answer_msg_id = answer_msg_id
        self.bytes = bytes
        self.status = status


@register
class MsgNewDetailedInfo(TLObject):
    """
    TL: msg_new_detailed_info  (0x809db6df)
    Type: MsgDetailedInfo

    answer_msg_id: long
    bytes: int
    status: int
    """
    CONSTRUCTOR_ID = 0x809db6df
    QUALNAME = 'msg_new_detailed_info'
    _PARAMS = (
        ('answer_msg_id', 'answer_msg_id', 'long'),
        ('bytes', 'bytes', 'int'),
        ('status', 'status', 'int'),
    )

    def __init__(self, answer_msg_id: int, bytes: int, status: int):
        self.answer_msg_id = answer_msg_id
        self.bytes = bytes
        self.status = status


@register
class DestroyAuthKeyOk(TLObject):
    """
    TL: destroy_auth_key_ok  (0xf660e1d4)
    Type: DestroyAuthKeyRes
    """
    CONSTRUCTOR_ID = 0xf660e1d4
    QUALNAME = 'destroy_auth_key_ok'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class DestroyAuthKeyNone(TLObject):
    """
    TL: destroy_auth_key_none  (0x0a9f2259)
    Type: DestroyAuthKeyRes
    """
    CONSTRUCTOR_ID = 0x0a9f2259
    QUALNAME = 'destroy_auth_key_none'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class DestroyAuthKeyFail(TLObject):
    """
    TL: destroy_auth_key_fail  (0xea109b13)
    Type: DestroyAuthKeyRes
    """
    CONSTRUCTOR_ID = 0xea109b13
    QUALNAME = 'destroy_auth_key_fail'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class EitaaUpdatesExpireToken(TLObject):
    """
    TL: eitaa_updates_expire_token  (0xdc252379)
    Type: EitaaUpdatesExpireToken
    """
    CONSTRUCTOR_ID = 0xdc252379
    QUALNAME = 'eitaa_updates_expire_token'
    _PARAMS = (
    )

    def __init__(self):
        pass


@register
class EitaaUpdatesToken(TLObject):
    """
    TL: eitaa_updates_token  (0xa56c1a31)
    Type: EitaaUpdatesToken

    token: string
    expire: int
    date: int
    """
    CONSTRUCTOR_ID = 0xa56c1a31
    QUALNAME = 'eitaa_updates_token'
    _PARAMS = (
        ('token', 'token', 'string'),
        ('expire', 'expire', 'int'),
        ('date', 'date', 'int'),
    )

    def __init__(self, token: str, expire: int, date: int):
        self.token = token
        self.expire = expire
        self.date = date


@register
class EitaaTokenUpdating(TLObject):
    """
    TL: eitaa_token_updating  (0xdc252375)
    Type: EitaaTokenUpdating
    """
    CONSTRUCTOR_ID = 0xdc252375
    QUALNAME = 'eitaa_token_updating'
    _PARAMS = (
    )

    def __init__(self):
        pass


from . import account, auth, channels, contacts, help, messages, payments, phone, photos, report, stats, stickers, storage, updates, upload
