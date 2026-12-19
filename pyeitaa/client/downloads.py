"""Downloading media and profile photos."""
import io
import os

from ..tl import functions, types
from ..tl.custom import Message

CHUNK = 128 * 1024


class DownloadMethods:

    async def download_file(self, location, file=None, *, file_size=None, part_size=CHUNK, progress_callback=None):
        """Download any InputFileLocation. `file` may be a path, a file object, or None to return bytes."""
        buffer = io.BytesIO()
        offset = 0
        while True:
            result = await self._call(functions.upload.GetFileRequest(
                location=location, offset=offset, limit=part_size, precise=True), pool="download",
                channel="download")
            data = getattr(result, "bytes", b"") or b""
            buffer.write(data)
            offset += len(data)
            if progress_callback:
                progress_callback(offset, file_size or offset)
            if len(data) < part_size or (file_size and offset >= file_size):
                break
        content = buffer.getvalue()
        if file is None or file is bytes:
            return content
        if isinstance(file, (str, os.PathLike)):
            directory = os.path.dirname(str(file))
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(file, "wb") as handle:
                handle.write(content)
            return str(file)
        file.write(content)
        return file

    async def download_media(self, message, file=None, *, progress_callback=None):
        """Download the photo or document of a message. Returns the path written, or bytes if file is bytes."""
        raw = message.raw if isinstance(message, Message) else message
        media = getattr(raw, "media", raw)
        if isinstance(media, types.MessageMediaPhoto):
            photo = media.photo
            sizes = [s for s in photo.sizes if hasattr(s, "type")]
            biggest = sizes[-1]
            location = types.InputPhotoFileLocation(id=photo.id, access_hash=photo.access_hash,
                                                    file_reference=photo.file_reference, thumb_size=biggest.type)
            size = getattr(biggest, "size", None)
            default_name = "photo_%s.jpg" % photo.id
        elif isinstance(media, types.MessageMediaDocument):
            document = media.document
            location = types.InputDocumentFileLocation(id=document.id, access_hash=document.access_hash,
                                                       file_reference=document.file_reference, thumb_size="")
            size = document.size
            default_name = "document_%s" % document.id
            for attribute in document.attributes or ():
                if isinstance(attribute, types.DocumentAttributeFilename):
                    default_name = attribute.file_name
        else:
            return None
        if file is None:
            file = default_name
        elif isinstance(file, str) and os.path.isdir(file):
            file = os.path.join(file, default_name)
        return await self.download_file(location, file, file_size=size, progress_callback=progress_callback)

    async def download_profile_photo(self, entity, file=None, *, big=True):
        entity = await self.get_entity(entity)
        photo = getattr(entity, "photo", None)
        if photo is None or not hasattr(photo, "photo_id"):
            return None
        peer = await self.get_input_entity(entity)
        source = photo.photo_big if big else photo.photo_small
        location = types.InputPeerPhotoFileLocation(peer=peer, photo_id=photo.photo_id, big=big,
                                                    volume_id=getattr(source, "volume_id", 0),
                                                    local_id=getattr(source, "local_id", 0))
        return await self.download_file(location, file or "profile_%s.jpg" % entity.id)
