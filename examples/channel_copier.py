"""
Channel copier: watches one or more source channels and republishes every new
post in your own channel as a fresh post (not a forward).

* text, photos, videos, files, voice and albums are downloaded and uploaded again
* channel ids (@username), eitaa.com links and hashtags are removed from the text
* your own signature (for example @my_channel) is added under the text
* edits and deletions in the source are mirrored to your copy (optional)

Usage:

    python channel_copier.py @source_channel @my_channel
    python channel_copier.py @source1,@source2 @my_channel --signature "@my_channel"
    python channel_copier.py @source @my_channel --keep-hashtags --no-sync

The logged in account must be an admin of the target channel with permission to post.
It joins public source channels automatically.

Only republish content you have the right to use.
"""
import argparse
import asyncio
import json
import logging
import os
import re
import tempfile

from pyeitaa import EitaaClient, events, functions, types, helpers

HASH = chr(35)
MENTION_RE = re.compile(r"(?<![\w.])@[A-Za-z][A-Za-z0-9_]{2,}")
LINK_RE = re.compile(r"(?:https?://)?(?:www\.)?(?:eitaa\.com|eitaa\.ir|ble\.ir|t\.me|telegram\.me|rubika\.ir|"
                     r"splus\.ir|igap\.net|bale\.ai)/\S*", re.IGNORECASE)
ANY_LINK_RE = re.compile(r"(?:https?://|www\.)\S+", re.IGNORECASE)
HASHTAG_RE = re.compile(re.escape(HASH) + r"[\w\u0600-\u06FF\u200c]+")
JUNK_LINE_RE = re.compile(r"^[\s\W_]*$")
LABEL_WORDS = {"منبع", "کانال", "کانال ما", "عضو شوید", "عضویت", "لینک", "لینک کانال", "آیدی", "ایدی", "join",
               "source", "link", "channel", "via", "به ما بپیوندید", "👇", "کپی با ذکر منبع"}
CAPTION_LIMIT = 1024
TEXT_LIMIT = 4096

log = logging.getLogger("copier")


class Cleaner:
    def __init__(self, signature, remove_mentions=True, remove_links=True, remove_all_links=False,
                 remove_hashtags=True, keep_words=()):
        self.signature = signature.strip()
        self.remove_mentions = remove_mentions
        self.remove_links = remove_links
        self.remove_all_links = remove_all_links
        self.remove_hashtags = remove_hashtags
        self.keep_words = {w.lower() for w in keep_words}

    def _keep(self, match):
        return match.group(0) if match.group(0).lower() in self.keep_words else ""

    def _clean_line(self, line):
        original = line
        if self.remove_all_links:
            line = ANY_LINK_RE.sub(self._keep, line)
        elif self.remove_links:
            line = LINK_RE.sub(self._keep, line)
        if self.remove_mentions:
            line = MENTION_RE.sub(self._keep, line)
        if self.remove_hashtags:
            line = HASHTAG_RE.sub(self._keep, line)
        line = re.sub(r"[ \t]{2,}", " ", line).strip()
        if line != original.strip():
            residue = line.strip(" :：-–—|.،,👈👇🔻🔺✅🆔📣📢🌐🔗")
            if not residue or line.endswith((":", "：")) or residue.lower() in LABEL_WORDS:
                return None
        return line

    def clean(self, text, limit):
        lines = []
        for line in (text or "").splitlines():
            line = self._clean_line(line)
            if line is None:
                continue
            if line and JUNK_LINE_RE.match(line) and (not lines or len(line) <= 3):
                continue
            lines.append(line)
        text = re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()
        if self.signature:
            room = limit - len(self.signature) - 2
            if len(text) > room:
                text = text[:max(0, room - 1)].rstrip() + "…"
            text = (text + "\n\n" + self.signature) if text else self.signature
        return text[:limit]


class IdMap:
    """Remembers which source post became which copy, for edits and deletions."""

    def __init__(self, path):
        self.path = path
        self.data = {}
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                self.data = json.load(f)

    def key(self, chat_id, msg_id):
        return "%s:%s" % (chat_id, msg_id)

    def get(self, chat_id, msg_id):
        return self.data.get(self.key(chat_id, msg_id))

    def set(self, chat_id, msg_id, copy_id):
        self.data[self.key(chat_id, msg_id)] = copy_id
        if len(self.data) > 20000:
            for old in list(self.data)[:5000]:
                del self.data[old]
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self.data, f)

    def pop(self, chat_id, msg_id):
        value = self.data.pop(self.key(chat_id, msg_id), None)
        if value is not None:
            with open(self.path, "w", encoding="utf-8") as f:
                json.dump(self.data, f)
        return value


class Copier:
    def __init__(self, client, sources, target, cleaner, sync=True, album_wait=1.5, map_path="copier_map.json"):
        self.client = client
        self.sources = sources
        self.target = target
        self.cleaner = cleaner
        self.sync = sync
        self.album_wait = album_wait
        self.ids = IdMap(map_path)
        self.albums = {}
        self.lock = asyncio.Lock()
        self.tasks = set()
        self.workdir = tempfile.mkdtemp(prefix="copier_")

    async def setup(self):
        for source in self.sources:
            try:
                await self.client.join_channel(source)
            except Exception as exc:
                log.debug("join %s: %s", source, exc)
        self.target_peer = await self.client.get_input_entity(self.target)
        chats = list(self.sources)
        self.client.add_event_handler(self.on_new, events.NewMessage(chats=chats, incoming=None))
        if self.sync:
            self.client.add_event_handler(self.on_edit, events.MessageEdited(chats=chats))
            self.client.add_event_handler(self.on_delete, events.MessageDeleted(chats=chats))

    async def on_new(self, event):
        message = event.message
        grouped_id = getattr(message.raw, "grouped_id", None)
        if grouped_id:
            bucket = self.albums.setdefault(grouped_id, [])
            bucket.append(message)
            if len(bucket) == 1:
                self._spawn(self._flush_album(event.chat_id, grouped_id))
            return
        self._spawn(self.copy_single(event.chat_id, message))

    def _spawn(self, coroutine):
        task = asyncio.ensure_future(coroutine)
        self.tasks.add(task)
        task.add_done_callback(self.tasks.discard)

    async def _flush_album(self, chat_id, grouped_id):
        await asyncio.sleep(self.album_wait)
        items = sorted(self.albums.pop(grouped_id, []), key=lambda m: m.id)
        await self.copy_album(chat_id, items)

    def _media_kind(self, message):
        media = message.media
        if isinstance(media, types.MessageMediaPhoto) and media.photo:
            return "photo"
        if isinstance(media, types.MessageMediaDocument) and media.document:
            return "document"
        return None

    async def _download(self, message):
        path = await message.download_media(self.workdir + os.sep)
        return path

    def _document_options(self, message):
        document = message.media.document
        attributes = [a for a in (document.attributes or ()) if not isinstance(a, types.DocumentAttributeFilename)]
        name = message.file_name or "file"
        return dict(force_document=True, file_name=name, attributes=attributes or None,
                    mime_type=document.mime_type)

    async def copy_single(self, chat_id, message):
        kind = self._media_kind(message)
        async with self.lock:
            try:
                if kind is None:
                    if not message.raw_text:
                        return
                    text = self.cleaner.clean(message.raw_text, TEXT_LIMIT)
                    sent = await self.client.send_message(self.target_peer, text, link_preview=False)
                else:
                    caption = self.cleaner.clean(message.raw_text, CAPTION_LIMIT)
                    path = await self._download(message)
                    try:
                        options = self._document_options(message) if kind == "document" else {}
                        sent = await self.client.send_file(self.target_peer, path, caption=caption, **options)
                    finally:
                        self._remove(path)
                if sent is not None:
                    self.ids.set(chat_id, message.id, sent.id)
                log.info("copied %s/%s -> %s", chat_id, message.id, getattr(sent, "id", "?"))
            except Exception:
                log.exception("failed to copy %s/%s", chat_id, message.id)

    async def copy_album(self, chat_id, messages):
        async with self.lock:
            paths = []
            try:
                caption_source = next((m.raw_text for m in messages if m.raw_text), "")
                caption = self.cleaner.clean(caption_source, CAPTION_LIMIT)
                multi = []
                for index, message in enumerate(messages):
                    kind = self._media_kind(message)
                    if kind is None:
                        continue
                    path = await self._download(message)
                    paths.append(path)
                    options = self._document_options(message) if kind == "document" else {}
                    options.pop("force_document", None)
                    uploaded = await self.client._file_to_media(path, force_document=kind == "document",
                                                                file_name=options.get("file_name"),
                                                                attributes=options.get("attributes"),
                                                                mime_type=options.get("mime_type"))
                    stored = await self.client(functions.messages.UploadMediaRequest(
                        peer=self.target_peer, media=uploaded))
                    if isinstance(stored, types.MessageMediaPhoto):
                        media = types.InputMediaPhoto(id=types.InputPhoto(
                            id=stored.photo.id, access_hash=stored.photo.access_hash,
                            file_reference=stored.photo.file_reference))
                    else:
                        media = types.InputMediaDocument(id=types.InputDocument(
                            id=stored.document.id, access_hash=stored.document.access_hash,
                            file_reference=stored.document.file_reference))
                    multi.append(types.InputSingleMedia(media=media, random_id=helpers.generate_random_long(),
                                                        message=caption if not multi else ""))
                if multi:
                    await self.client(functions.messages.SendMultiMediaRequest(
                        peer=self.target_peer, multi_media=multi))
                    log.info("copied album of %d from %s", len(multi), chat_id)
            except Exception:
                log.exception("failed to copy album from %s", chat_id)
            finally:
                for path in paths:
                    self._remove(path)

    async def on_edit(self, event):
        copy_id = self.ids.get(event.chat_id, event.message.id)
        if copy_id is None:
            return
        limit = TEXT_LIMIT if self._media_kind(event.message) is None else CAPTION_LIMIT
        try:
            await self.client.edit_message(self.target_peer, copy_id, self.cleaner.clean(event.message.raw_text, limit))
        except Exception as exc:
            log.debug("edit skipped: %s", exc)

    async def on_delete(self, event):
        for msg_id in event.deleted_ids:
            copy_id = self.ids.pop(event.chat_id, msg_id)
            if copy_id is not None:
                try:
                    await self.client.delete_messages(self.target_peer, [copy_id])
                except Exception as exc:
                    log.debug("delete skipped: %s", exc)

    @staticmethod
    def _remove(path):
        try:
            if path and os.path.exists(path):
                os.remove(path)
        except OSError:
            pass


def parse_args():
    parser = argparse.ArgumentParser(description="Copy new posts from source channels to your channel")
    parser.add_argument("sources", help="source channel(s), comma separated: @a,@b or numeric ids")
    parser.add_argument("target", help="your channel, for example @my_channel")
    parser.add_argument("--signature", help="text added under every post (default: the target channel id)")
    parser.add_argument("--keep-hashtags", action="store_true", help="do not remove hashtags")
    parser.add_argument("--keep-mentions", action="store_true", help="do not remove @ids")
    parser.add_argument("--keep-links", action="store_true", help="do not remove messenger links")
    parser.add_argument("--remove-all-links", action="store_true", help="remove every http link, not only messengers")
    parser.add_argument("--keep", default="", help="comma separated words never removed, e.g. @partner")
    parser.add_argument("--no-sync", action="store_true", help="do not mirror edits and deletions")
    parser.add_argument("--session", default="copier", help="session file name")
    return parser.parse_args()


def parse_peer(value):
    value = value.strip()
    return int(value) if value.lstrip("-").isdigit() else value


async def main():
    args = parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    sources = [parse_peer(s) for s in args.sources.split(",") if s.strip()]
    target = parse_peer(args.target)
    signature = args.signature if args.signature is not None else (target if isinstance(target, str) else "")
    cleaner = Cleaner(signature, remove_mentions=not args.keep_mentions, remove_links=not args.keep_links,
                      remove_all_links=args.remove_all_links, remove_hashtags=not args.keep_hashtags,
                      keep_words=[w.strip() for w in args.keep.split(",") if w.strip()] + [signature])
    client = EitaaClient(args.session, updates_interval=0.8, fast_updates_interval=0.3)
    await client.start()
    copier = Copier(client, sources, target, cleaner, sync=not args.no_sync)
    await copier.setup()
    me = await client.get_me()
    print("%s is copying %s -> %s. Press Ctrl+C to stop." % (me.first_name, ", ".join(map(str, sources)), target))
    await client.run_until_disconnected()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
