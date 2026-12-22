"""Uploading files and sending media."""
import hashlib
import io
import os

from .. import utils
from ..helpers import generate_random_long
from ..tl import functions, types
from ..tl.custom import Message

SMALL_LIMIT = 10 * 1024 * 1024
PART_SIZE = 128 * 1024


class UploadMethods:

    async def upload_file(self, file, *, file_name=None, part_size=PART_SIZE, progress_callback=None):
        """Upload a path, bytes or file-like object to the upload servers. Returns InputFile/InputFileBig."""
        if isinstance(file, (types.InputFile, types.InputFileBig)):
            return file
        if isinstance(file, (str, os.PathLike)):
            file_name = file_name or os.path.basename(str(file))
            with open(file, "rb") as handle:
                data = handle.read()
        elif isinstance(file, (bytes, bytearray)):
            data = bytes(file)
        else:
            data = file.read()
            file_name = file_name or os.path.basename(getattr(file, "name", "") or "") or None
        file_name = file_name or "file"
        file_id = generate_random_long()
        total = max(1, (len(data) + part_size - 1) // part_size)
        big = len(data) > SMALL_LIMIT
        for index in range(total):
            chunk = data[index * part_size:(index + 1) * part_size]
            if big:
                request = functions.upload.SaveBigFilePartRequest(
                    file_id=file_id, file_part=index, file_total_parts=total, bytes=chunk)
            else:
                request = functions.upload.SaveFilePartRequest(file_id=file_id, file_part=index, bytes=chunk)
            try:
                await self._call(request, pool="upload", channel="upload")
            except (ConnectionError, OSError):
                await self._call(request, pool="client", channel="upload")
            if progress_callback:
                progress_callback(min((index + 1) * part_size, len(data)), len(data))
        if big:
            return types.InputFileBig(id=file_id, parts=total, name=file_name)
        return types.InputFile(id=file_id, parts=total, name=file_name, md5_checksum=hashlib.md5(data).hexdigest())

    async def _file_to_media(self, file, *, force_document=False, file_name=None, progress_callback=None,
                             attributes=None, mime_type=None):
        if isinstance(file, (types.InputMediaUploadedPhoto, types.InputMediaUploadedDocument,
                             types.InputMediaPhoto, types.InputMediaDocument)):
            return file
        name = file_name or (os.path.basename(str(file)) if isinstance(file, (str, os.PathLike)) else None)
        uploaded = await self.upload_file(file, file_name=name, progress_callback=progress_callback)
        if utils.is_image(uploaded.name) and not force_document:
            return types.InputMediaUploadedPhoto(file=uploaded)
        default_attributes, guessed_mime = utils.get_attributes(uploaded.name)
        return types.InputMediaUploadedDocument(file=uploaded, mime_type=mime_type or guessed_mime,
                                                attributes=attributes or default_attributes,
                                                force_file=force_document or None)

    async def send_file(self, entity, file, *, caption="", force_document=False, file_name=None, reply_to=None,
                        silent=None, progress_callback=None, attributes=None, mime_type=None,
                        formatting_entities=None):
        """Send a photo or document. `file` may be a path, bytes, a file object or an uploaded InputFile."""
        peer = await self.get_input_entity(entity)
        media = await self._file_to_media(file, force_document=force_document, file_name=file_name,
                                          progress_callback=progress_callback, attributes=attributes,
                                          mime_type=mime_type)
        if isinstance(reply_to, Message):
            reply_to = reply_to.id
        request = functions.messages.SendMediaRequest(peer=peer, media=media, message=caption or "",
                                                      reply_to_msg_id=reply_to, silent=silent,
                                                      entities=formatting_entities)
        result = await self(request)
        return self._message_from_result(result, request, peer)
