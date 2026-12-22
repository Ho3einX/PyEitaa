"""
Live clock for your Eitaa profile, synced to Tehran time.

Every minute, exactly on the minute:
  * profile : renders the time (12:23) into a fresh image with a different font and
              style, sets it as your profile photo and deletes the previous clock photo
  * name    : updates your first name from a template, for example  Vex {time}
  * bio     : updates your bio from a template, for example  this is bio {time}

The next image is rendered and uploaded a few seconds before the minute starts,
so at hh:mm:00 only one small request is left and the change lands almost instantly.

Commands (send them yourself, in any chat, from any device):

  .profile on | off
  .name on | off
  .name set Vex {time}
  .bio on | off
  .bio set this is bio {time}
  .clock                      status of all three

Template placeholders:
  {time}      12:23            {time_fa}   ۱۲:۲۳
  {date}      2026-12-22       {jdate}     1405/10/01
  {jdate_fa}  ۱۴۰۵/۱۰/۰۱       {weekday}   سه‌شنبه
  {hour} {minute}

Fonts: put any .ttf or .otf files in a "fonts" folder next to this script; a different
one is used every minute. Without that folder the script looks for common system fonts.

Turning a feature off restores your original name or bio and removes the clock photo.
Settings survive restarts (clock_state.json).

Requires Pillow:  pip install pillow

Run:
  python live_clock.py
"""
import asyncio
import datetime
import glob
import io
import json
import logging
import os
import random
import time

from PIL import Image, ImageDraw, ImageFilter, ImageFont

from pyeitaa import EitaaClient, events, functions, types
from pyeitaa.errors import FloodWaitError, RPCError

try:
    from zoneinfo import ZoneInfo
    TEHRAN = ZoneInfo("Asia/Tehran")
except Exception:
    TEHRAN = datetime.timezone(datetime.timedelta(hours=3, minutes=30), "Asia/Tehran")

logging.basicConfig(level=logging.WARNING, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("live_clock")
log.setLevel(logging.INFO)

HERE = os.path.dirname(os.path.abspath(__file__))
STATE_FILE = os.path.join(HERE, "clock_state.json")
FONT_DIR = os.path.join(HERE, "fonts")
SIZE = 640
PREPARE_AHEAD = 6.0
NAME_LIMIT = 64
BIO_LIMIT = 70

FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
WEEKDAYS_FA = ["دوشنبه", "سه‌شنبه", "چهارشنبه", "پنجشنبه", "جمعه", "شنبه", "یکشنبه"]

THEMES = [
    {"top": (11, 11, 13), "bottom": (60, 8, 14), "text": (242, 239, 232), "glow": (224, 30, 43)},
    {"top": (5, 8, 20), "bottom": (30, 18, 70), "text": (235, 232, 255), "glow": (139, 92, 246)},
    {"top": (0, 0, 0), "bottom": (25, 25, 25), "text": (255, 255, 255), "glow": (120, 120, 120)},
    {"top": (3, 20, 24), "bottom": (8, 70, 80), "text": (220, 255, 250), "glow": (0, 220, 200)},
    {"top": (20, 10, 0), "bottom": (90, 45, 0), "text": (255, 236, 200), "glow": (255, 150, 30)},
    {"top": (242, 239, 232), "bottom": (205, 198, 186), "text": (20, 20, 22), "glow": (193, 18, 31)},
]

SYSTEM_FONT_GLOBS = [
    "/usr/share/fonts/**/*.ttf", "/usr/share/fonts/**/*.otf",
    "/Library/Fonts/*.ttf", "/System/Library/Fonts/*.ttf", "/System/Library/Fonts/Supplemental/*.ttf",
    "C:/Windows/Fonts/*.ttf",
]


def gregorian_to_jalali(gy, gm, gd):
    g_d_m = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]
    gy2 = gy + 1 if gm > 2 else gy
    days = 355666 + (365 * gy) + ((gy2 + 3) // 4) - ((gy2 + 99) // 100) + ((gy2 + 399) // 400) + gd + g_d_m[gm - 1]
    jy = -1595 + (33 * (days // 12053))
    days %= 12053
    jy += 4 * (days // 1461)
    days %= 1461
    if days > 365:
        jy += (days - 1) // 365
        days = (days - 1) % 365
    if days < 186:
        jm = 1 + days // 31
        jd = 1 + days % 31
    else:
        jm = 7 + (days - 186) // 30
        jd = 1 + (days - 186) % 30
    return jy, jm, jd


def placeholders(moment):
    jy, jm, jd = gregorian_to_jalali(moment.year, moment.month, moment.day)
    hm = moment.strftime("%H:%M")
    jdate = "%04d/%02d/%02d" % (jy, jm, jd)
    return {
        "time": hm,
        "time_fa": hm.translate(FA_DIGITS),
        "hour": moment.strftime("%H"),
        "minute": moment.strftime("%M"),
        "date": moment.strftime("%Y-%m-%d"),
        "jdate": jdate,
        "jdate_fa": jdate.translate(FA_DIGITS),
        "weekday": WEEKDAYS_FA[moment.weekday()],
    }


def render(template, moment, limit):
    try:
        text = template.format(**placeholders(moment))
    except (KeyError, IndexError, ValueError):
        text = template.replace("{time}", moment.strftime("%H:%M"))
    return text[:limit]


class State:
    DEFAULTS = {
        "profile": False,
        "name": False,
        "bio": False,
        "name_template": "{time}",
        "bio_template": "{time}",
        "original_name": None,
        "original_bio": None,
        "clock_photos": [],
    }

    def __init__(self, path):
        self.path = path
        self.data = dict(self.DEFAULTS)
        if os.path.exists(path):
            try:
                with open(path, encoding="utf-8") as handle:
                    self.data.update(json.load(handle))
            except (OSError, ValueError):
                log.warning("state file unreadable, starting fresh")

    def __getitem__(self, key):
        return self.data[key]

    def __setitem__(self, key, value):
        self.data[key] = value
        self.save()

    def save(self):
        tmp = self.path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as handle:
            json.dump(self.data, handle, ensure_ascii=False, indent=2)
        os.replace(tmp, self.path)


class FontPool:
    def __init__(self):
        files = sorted(glob.glob(os.path.join(FONT_DIR, "*.ttf")) + glob.glob(os.path.join(FONT_DIR, "*.otf")))
        if not files:
            for pattern in SYSTEM_FONT_GLOBS:
                files.extend(glob.glob(pattern, recursive=True))
        self.files = [f for f in files if self._usable(f)]
        random.shuffle(self.files)
        self.index = 0
        log.info("fonts available: %d", len(self.files))

    @staticmethod
    def _usable(path):
        try:
            font = ImageFont.truetype(path, 40)
            return font.getbbox("0123456789:")[2] > 0
        except Exception:
            return False

    def next(self, size):
        if not self.files:
            try:
                return ImageFont.load_default(size=size)
            except TypeError:
                return ImageFont.load_default()
        path = self.files[self.index % len(self.files)]
        self.index += 1
        return ImageFont.truetype(path, size)


def draw_clock(text, fonts, moment):
    theme = random.choice(THEMES)
    image = Image.new("RGB", (SIZE, SIZE))
    pixels = ImageDraw.Draw(image)
    for y in range(SIZE):
        t = y / (SIZE - 1)
        color = tuple(int(theme["top"][i] + (theme["bottom"][i] - theme["top"][i]) * t) for i in range(3))
        pixels.line([(0, y), (SIZE, y)], fill=color)

    font = fonts.next(200)
    box = pixels.textbbox((0, 0), text, font=font)
    width, height = box[2] - box[0], box[3] - box[1]
    if width > SIZE * 0.86:
        scale = SIZE * 0.86 / width
        font = font.font_variant(size=max(20, int(200 * scale))) if hasattr(font, "font_variant") else font
        box = pixels.textbbox((0, 0), text, font=font)
        width, height = box[2] - box[0], box[3] - box[1]
    x = (SIZE - width) / 2 - box[0]
    y = (SIZE - height) / 2 - box[1] - 20

    glow = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
    ImageDraw.Draw(glow).text((x, y), text, font=font, fill=theme["glow"] + (255,))
    glow = glow.filter(ImageFilter.GaussianBlur(18))
    image.paste(glow, (0, 0), glow)
    pixels = ImageDraw.Draw(image)
    pixels.text((x, y), text, font=font, fill=theme["text"])

    info = placeholders(moment)
    small = fonts.next(34) if fonts.files else font
    caption = info["date"] + "   " + info["jdate"]
    cbox = pixels.textbbox((0, 0), caption, font=small)
    pixels.text(((SIZE - (cbox[2] - cbox[0])) / 2, SIZE - 110), caption, font=small, fill=theme["glow"])

    buffer = io.BytesIO()
    image.save(buffer, "JPEG", quality=92, optimize=True)
    return buffer.getvalue()


class LiveClock:
    def __init__(self, client):
        self.client = client
        self.state = State(STATE_FILE)
        self.fonts = FontPool()
        self.lock = asyncio.Lock()
        self.prepared = None
        self.blocked_until = {"profile": 0.0, "name": 0.0, "bio": 0.0}
        self.last_text = {"name": None, "bio": None}

    async def _call(self, key, request):
        if time.time() < self.blocked_until[key]:
            return None
        try:
            return await self.client(request)
        except FloodWaitError as error:
            self.blocked_until[key] = time.time() + error.seconds + 1
            log.warning("%s: flood wait %ss", key, error.seconds)
        except RPCError as error:
            log.warning("%s: %s", key, error)
        return None

    async def _current_profile(self):
        me = await self.client.get_me()
        full = await self.client.get_full_user("me")
        about = getattr(full, "about", None)
        if about is None and hasattr(full, "full_user"):
            about = full.full_user.about
        return me.first_name or "", about or ""

    async def _prepare(self, moment):
        text = moment.strftime("%H:%M")
        data = await asyncio.get_running_loop().run_in_executor(None, draw_clock, text, self.fonts, moment)
        uploaded = await self.client.upload_file(data, file_name="clock.jpg")
        self.prepared = (text, uploaded)

    async def _apply_profile(self, moment):
        text = moment.strftime("%H:%M")
        if not self.prepared or self.prepared[0] != text:
            await self._prepare(moment)
        uploaded = self.prepared[1]
        self.prepared = None
        result = await self._call("profile", functions.photos.UploadProfilePhotoRequest(file=uploaded))
        if result is None:
            return
        photo = result.photo
        old = list(self.state["clock_photos"])
        self.state["clock_photos"] = old + [[photo.id, photo.access_hash, photo.file_reference.hex()]]
        await self._delete_photos(old)

    async def _delete_photos(self, entries):
        if not entries:
            return
        ids = [types.InputPhoto(id=e[0], access_hash=e[1], file_reference=bytes.fromhex(e[2])) for e in entries]
        result = await self._call("profile", functions.photos.DeletePhotosRequest(id=ids))
        if result is not None:
            gone = {e[0] for e in entries}
            self.state["clock_photos"] = [e for e in self.state["clock_photos"] if e[0] not in gone]

    async def _apply_text(self, key, moment):
        limit = NAME_LIMIT if key == "name" else BIO_LIMIT
        text = render(self.state[key + "_template"], moment, limit)
        if not text.strip() or text == self.last_text[key]:
            return
        if key == "name":
            request = functions.account.UpdateProfileRequest(first_name=text)
        else:
            request = functions.account.UpdateProfileRequest(about=text)
        if await self._call(key, request) is not None:
            self.last_text[key] = text

    async def tick(self, moment, only=None):
        def wanted(key):
            return self.state[key] and (only is None or key == only)
        async with self.lock:
            jobs = []
            if wanted("profile"):
                jobs.append(self._apply_profile(moment))
            if wanted("name"):
                jobs.append(self._apply_text("name", moment))
            if wanted("bio"):
                jobs.append(self._apply_text("bio", moment))
            if jobs:
                started = time.perf_counter()
                results = await asyncio.gather(*jobs, return_exceptions=True)
                errors = [r for r in results if isinstance(r, BaseException)]
                for error in errors:
                    log.warning("%s failed: %s", moment.strftime("%H:%M"), error)
                if not errors:
                    log.info("%s applied in %.0f ms", moment.strftime("%H:%M"), (time.perf_counter() - started) * 1000)

    async def run(self):
        if not self.state["profile"] and self.state["clock_photos"]:
            await self._delete_photos(list(self.state["clock_photos"]))
        if any(self.state[k] for k in ("profile", "name", "bio")):
            await self.tick(datetime.datetime.now(TEHRAN))
        while True:
            now = time.time()
            boundary = (int(now) // 60 + 1) * 60
            prepare_at = boundary - PREPARE_AHEAD
            if self.state["profile"] and now < prepare_at:
                await asyncio.sleep(prepare_at - now)
                moment = datetime.datetime.fromtimestamp(boundary, TEHRAN)
                try:
                    await self._prepare(moment)
                except Exception as error:
                    log.warning("prepare failed: %s", error)
            remaining = boundary - time.time()
            if remaining > 0.05:
                await asyncio.sleep(remaining - 0.05)
            while time.time() < boundary:
                await asyncio.sleep(0.005)
            try:
                await self.tick(datetime.datetime.fromtimestamp(boundary, TEHRAN))
            except Exception as error:
                log.warning("tick failed: %s", error)

    async def set_feature(self, key, on):
        async with self.lock:
            if on == self.state[key]:
                return
            if key in ("name", "bio") and on:
                name, about = await self._current_profile()
                self.state["original_" + key] = name if key == "name" else about
            self.state[key] = on
            if key in self.last_text:
                self.last_text[key] = None
            if not on:
                if key == "profile":
                    self.prepared = None
                    await self._delete_photos(list(self.state["clock_photos"]))
                elif key == "name":
                    original = self.state["original_name"]
                    if original:
                        await self._call("name", functions.account.UpdateProfileRequest(first_name=original))
                else:
                    original = self.state["original_bio"]
                    await self._call("bio", functions.account.UpdateProfileRequest(about=original or ""))
        if on:
            await self.tick(datetime.datetime.now(TEHRAN), only=key)

    def status(self):
        def flag(key):
            return "on" if self.state[key] else "off"
        now = datetime.datetime.now(TEHRAN)
        return "\n".join([
            "Tehran  %s" % now.strftime("%H:%M:%S"),
            "profile: %s" % flag("profile"),
            "name: %s   %s" % (flag("name"), self.state["name_template"]),
            "bio: %s   %s" % (flag("bio"), self.state["bio_template"]),
            "fonts: %d" % len(self.fonts.files),
        ])


client = EitaaClient("clock", updates_interval=0.6, fast_updates_interval=0.25)
clock = LiveClock(client)


@client.on(events.NewMessage(outgoing=True, pattern=r"^\.(profile|name|bio)\s+(on|off)$"))
async def toggle(event):
    key, value = event.pattern_match.group(1), event.pattern_match.group(2)
    await event.edit("%s: %s ..." % (key, value))
    await clock.set_feature(key, value == "on")
    await event.edit("%s: %s" % (key, value))


@client.on(events.NewMessage(outgoing=True, pattern=r"^\.(name|bio)\s+set\s+(.+)$"))
async def set_template(event):
    key, template = event.pattern_match.group(1), event.pattern_match.group(2).strip()
    clock.state[key + "_template"] = template
    clock.last_text[key] = None
    preview = render(template, datetime.datetime.now(TEHRAN), NAME_LIMIT if key == "name" else BIO_LIMIT)
    await event.edit("%s template saved\n%s" % (key, preview))
    if clock.state[key]:
        await clock.tick(datetime.datetime.now(TEHRAN), only=key)


@client.on(events.NewMessage(outgoing=True, pattern=r"^\.clock$"))
async def status(event):
    await event.edit(clock.status())


async def main():
    me = await client.get_me()
    print("Live clock running for %s. Commands: .profile on|off  .name on|off  .bio on|off  .clock" % me.first_name)
    client.loop.create_task(clock.run())


client.start()
client.loop.run_until_complete(main())
client.run_until_disconnected()
