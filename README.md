<p align="center">
  <img src="assets/banner.png" alt="EitaaPy, created by CipherX" width="100%">
</p>

<h1 align="center">EitaaPy</h1>
<p align="center"><b>Created by CipherX</b></p>

<p align="center">
  <a href="https://pypi.org/project/eitaax/"><img src="https://img.shields.io/pypi/v/eitaax?style=for-the-badge&color=orange&label=pypi" alt="PyPI"></a>
  <a href="https://pepy.tech/project/eitaax"><img src="https://img.shields.io/pepy/dt/eitaax?style=for-the-badge&color=orange&label=downloads" alt="Downloads"></a>
  <a href="https://github.com/Ho3einX/PyEitaa/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/Ho3einX/PyEitaa/ci.yml?style=for-the-badge&color=orange&label=tests" alt="Tests"></a>
  <a href="https://github.com/Ho3einX/PyEitaa/releases/latest"><img src="https://img.shields.io/github/v/release/Ho3einX/PyEitaa?style=for-the-badge&color=orange" alt="Release"></a>
  <img src="https://img.shields.io/badge/python-3.9%2B-orange?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/asyncio-native-orange?style=for-the-badge" alt="asyncio">
  <img src="https://img.shields.io/badge/API%20layer-135-orange?style=for-the-badge" alt="Layer 135">
  <img src="https://img.shields.io/badge/dependencies-zero-orange?style=for-the-badge" alt="Zero dependencies">
  <img src="https://img.shields.io/badge/license-MIT-orange?style=for-the-badge" alt="MIT">
</p>

<p align="center">
  A modern, fully asynchronous Python library for the Eitaa messenger.<br>
  Log in as a user, send and receive messages, manage chats and files, and call every method of the Eitaa API.
</p>

<p align="center">
  <a href="https://ho3einx.github.io/PyEitaa/">Documentation</a> ·
  <a href="docs/API_REFERENCE.md">Raw API reference</a> ·
  <a href="examples">Examples</a> ·
  <a href="https://github.com/Ho3einX/PyEitaa/issues">Issues</a>
</p>

---

Highlights
----------

| | |
|---|---|
| **Complete API** | All 443 methods and 1038 types of API layer 135, generated from the official schema |
| **High level client** | `send_message`, `send_file`, `iter_dialogs`, `iter_messages`, `download_media`, `edit_message` and more |
| **Events** | Decorator based handlers with filters for new, edited, deleted and read messages and user status |
| **Fast updates** | Adaptive polling on a dedicated keep-alive connection, from 0.3 s after activity, far quicker than the official 35 s cycle |
| **Sessions** | SQLite file, in-memory or portable string sessions |
| **Security** | Two step verification (SRP) for login and for changing the password |
| **Zero dependencies** | Pure Python standard library, works on Windows, Linux and macOS |

Contents
--------

1. Installation
2. Quick start
3. The client
4. Authentication
5. Messages
6. Files and media
7. Dialogs, chats and users
8. Events and updates
9. Message and Dialog objects
10. Raw API
11. Sessions
12. Errors
13. How it works
14. Project layout
15. Persian guide (راهنمای فارسی)

---

Installation
------------

```bash
pip install eitaax
```

With the live clock extras (Pillow, certifi):

```bash
pip install "eitaax[clock]"
```

Upgrade to the newest commit:

```bash
pip install --no-cache-dir --force-reinstall git+https://github.com/Ho3einX/PyEitaa
```

Python 3.9 or newer is required. The package is published on PyPI as `eitaax` and imported as `pyeitaa`.

Quick start
-----------

```python
from pyeitaa import EitaaClient, events

client = EitaaClient("me")


@client.on(events.NewMessage(incoming=True, pattern=r"(?i)^ping$"))
async def handler(event):
    await event.reply("pong")


client.start()
client.run_until_disconnected()
```

On the first run `client.start()` asks for the phone number, the login code and, if enabled, the two step
password. The session is stored in `me.session`, so later runs log in directly.

Script style, without handlers:

```python
import asyncio
from pyeitaa import EitaaClient


async def main():
    async with EitaaClient("me") as client:
        me = await client.get_me()
        print("Logged in as", me.first_name)
        await client.send_message("me", "Hello from EitaaPy")


asyncio.run(main())
```

---

The client
----------

```python
EitaaClient(
    session="pyeitaa",
    api_id=1025907,
    api_hash="452b0359b988148995f22ff0f4229750",
    *,
    proxy=None,
    timeout=30,
    request_retries=3,
    device_model=None,
    system_version=None,
    app_version=None,
    lang_code="fa",
    receive_updates=True,
    updates_interval=1.0,
    fast_updates_interval=0.3,
    loop=None,
    base_logger=None,
)
```

| Argument | Meaning |
|---|---|
| `session="pyeitaa"` | File name, a Session object, or None for memory only |
| `api_id=1025907` | Defaults are the official web client values |
| `proxy=None` | "http://user:pass@host:port" |
| `timeout=30` | Seconds per HTTP request |
| `request_retries=3` | Retries on network failures |
| `device_model=None` | Shown in the active sessions list |
| `receive_updates=True` | Set False for send only scripts |
| `updates_interval=1.0` | Slowest poll interval when the account is quiet |
| `fast_updates_interval=0.3` | Poll interval right after activity |

| Method | Description |
|---|---|
| `start(phone=None, password=None, *, code_callback=None, first_name="New User", last_name="", max_attempts=3)` | Connects and makes sure the account is logged in, asking for anything missing. Works with and without `await`. |
| `connect()` | Opens the connection without logging in. |
| `disconnect()` | Stops updates, closes connections and saves the session. |
| `is_connected()` | `True` while connected. |
| `run_until_disconnected()` | Blocks until `disconnect()` is called; keeps handlers running. |
| `await client(request)` | Sends any raw API request and returns its result. |
| `with client:` / `async with client:` | Calls `start()` on enter and `disconnect()` on exit. |

Authentication
--------------

| Method | Description |
|---|---|
| `is_user_authorized()` | Returns `True` when the session is logged in. |
| `send_code_request(phone)` | Sends the login code to the phone. Returns `auth.SentCode`. |
| `sign_in(phone=None, code=None, *, password=None, phone_code_hash=None)` | Logs in with the code, or with the two step password when `password` is given. |
| `sign_up(code, first_name, last_name="", *, phone=None, phone_code_hash=None)` | Creates an account for a phone that is not registered yet. |
| `log_out()` | Ends the session on the server and deletes it locally. |
| `edit_2fa(current_password=None, new_password=None, *, hint="", email=None)` | Sets, changes or removes the two step password. |
| `get_me(input_peer=False)` | Returns your own `User` (or `InputPeerUser`). |

Manual login, for bots that cannot use `input()`:

```python
from pyeitaa import errors

await client.connect()
if not await client.is_user_authorized():
    await client.send_code_request("+989121234567")
    code = input("Code: ")
    try:
        await client.sign_in("+989121234567", code)
    except errors.SessionPasswordNeededError:
        await client.sign_in(password="my 2FA password")
```

Messages
--------

| Method | Description |
|---|---|
| `send_message(entity, message="", *, reply_to=None, silent=None, link_preview=True, buttons=None, formatting_entities=None, schedule=None, file=None, background=None, clear_draft=False)` | Sends text (or a file when `file` is set). Returns the sent `Message`. |
| `edit_message(entity, message_id, text=None, *, link_preview=True, formatting_entities=None, buttons=None, file=None)` | Edits the text or media of a message. |
| `delete_messages(entity, message_ids, *, revoke=True)` | Deletes one or more messages, for everyone when `revoke=True`. |
| `forward_messages(entity, messages, from_peer, *, silent=None, drop_author=None)` | Forwards messages from another chat. |
| `get_messages(entity, limit=None, *, ids=None, **kwargs)` | Returns a list of messages, or specific ones with `ids=`. |
| `iter_messages(entity, limit=None, *, offset_id=0, offset_date=None, add_offset=0, max_id=0, min_id=0, search=None, reverse=False, from_user=None)` | Async iterator over the history, newest first; `search` filters by text, `reverse=True` goes oldest first. |
| `send_read_acknowledge(entity, message=None, *, max_id=None)` | Marks messages as read. |
| `send_typing(entity, action=None)` | Shows "typing..." (or another action) in a chat. |
| `pin_message(entity, message, *, notify=False, pm_oneside=False)` | Pins a message. |
| `unpin_message(entity, message)` | Unpins a message. |

```python
msg = await client.send_message("@username", "Hello", silent=True)
await client.edit_message("@username", msg.id, "Hello again")

async for m in client.iter_messages("me", limit=10, search="invoice"):
    print(m.id, m.date, m.text)

await client.forward_messages("me", [10, 11], from_peer="@channel")
await client.delete_messages("me", [msg.id])
```

`entity` can be a user id, a chat id (`-100...` for channels), `"me"`, a `@username`, a phone number,
an `https://eitaa.com/...` link, or any `InputPeer` object.

Files and media
---------------

| Method | Description |
|---|---|
| `send_file(entity, file, *, caption="", force_document=False, file_name=None, reply_to=None, silent=None, progress_callback=None, attributes=None, mime_type=None, ...)` | Sends a photo or document from a path, bytes or file object. Images are sent as photos unless `force_document=True`. |
| `upload_file(file, *, file_name=None, part_size=131072, progress_callback=None)` | Uploads a file once and returns an `InputFile` you can reuse. |
| `download_media(message, file=None, *, progress_callback=None)` | Downloads the photo or document of a message. Returns the written path, or bytes when `file=bytes`. |
| `download_file(location, file=None, *, file_size=None, part_size=131072, progress_callback=None)` | Downloads any `InputFileLocation`. |
| `download_profile_photo(entity, file=None, *, big=True)` | Downloads the profile photo of a user, group or channel. |

```python
def progress(done, total):
    print("%d / %d bytes" % (done, total))

await client.send_file("me", "photo.jpg", caption="Sunset")
await client.send_file("me", "report.pdf", force_document=True, progress_callback=progress)

async for m in client.iter_messages("@channel", limit=20):
    if m.media:
        path = await m.download_media("downloads/")
        print("saved", path)
```

Dialogs, chats and users
------------------------

| Method | Description |
|---|---|
| `iter_dialogs(limit=None, *, archived=None, ignore_pinned=False)` | Async iterator over your chats as `Dialog` objects. |
| `get_dialogs(limit=None, **kwargs)` | Same as above, as a list. |
| `get_entity(entity)` | Full `User`, `Chat` or `Channel` for an id, username, phone or link. |
| `get_input_entity(peer)` | The matching `InputPeer`, using the session cache when possible. |
| `get_peer_id(peer, add_mark=True)` | Numeric id of a peer (`-100...` style for channels). |
| `get_full_user(user="me")` | `users.UserFull` with bio and settings. |
| `iter_participants(entity, limit=None, *, search="")` | Async iterator over members of a group or channel. |
| `get_participants(entity, limit=None, **kwargs)` | Same as above, as a list. |
| `join_channel(entity)` | Joins a public channel or supergroup. |
| `join_by_link(link)` | Joins through an invite link. |
| `leave_channel(entity)` | Leaves a channel or supergroup. |

```python
async for d in client.iter_dialogs(limit=30):
    kind = "user" if d.is_user else "group" if d.is_group else "channel"
    print(d.id, kind, d.name, d.unread_count)

members = await client.get_participants("@my_group", limit=500)
print(len(members), "members")
```

Events and updates
------------------

Register handlers with the `@client.on(...)` decorator or `client.add_event_handler(callback, event)`.

| Event | Filters | Useful attributes |
|---|---|---|
| `events.NewMessage` | `chats`, `blacklist_chats`, `incoming`, `outgoing`, `from_users`, `forwards`, `pattern`, `func` | `message`, `text`, `chat_id`, `sender_id`, `pattern_match`, `out` |
| `events.MessageEdited` | same as NewMessage | same as NewMessage |
| `events.MessageDeleted` | `chats`, `func` | `deleted_ids`, `deleted_id` |
| `events.MessageRead` | `chats`, `inbox`, `func` | `max_id`, `inbox`, `outbox` |
| `events.UserUpdate` | `chats`, `func` | `user_id`, `status`, `online`, `typing`, `action` |
| `events.Raw` | `types`, `func` | the raw update object |

Event methods: `await event.reply(text)`, `await event.respond(text)`, `await event.edit(text)`,
`await event.delete()`, `await event.get_sender()`.

| Method | Description |
|---|---|
| `on(event=None)` | Decorator that registers a handler. |
| `add_event_handler(callback, event=None)` | Registers a handler without a decorator. |
| `remove_event_handler(callback, event=None)` | Removes a handler. |
| `list_event_handlers()` | Returns `(callback, event)` pairs. |
| `catch_up()` | Polls for updates immediately. |
| `add_update_source(source)` | Plugs in an extra source of updates (see `examples/custom_update_source.py`). |

```python
@client.on(events.NewMessage(outgoing=True, pattern=r"^\.echo (.+)"))
async def echo(event):
    await event.edit(event.pattern_match.group(1))


@client.on(events.NewMessage(chats=["@my_group"], func=lambda e: e.message.photo))
async def photos(event):
    await event.message.download_media("photos/")


@client.on(events.MessageDeleted())
async def deleted(event):
    print("deleted", event.deleted_ids)
```

A complete real world example, `examples/channel_copier.py`, republishes new posts of source channels in
your own channel, removing ids, links and hashtags and adding your signature.

`examples/live_clock.py` keeps a live Tehran clock on your profile: every minute, exactly on the minute, it
renders the time into a new photo (a different font each minute), sets it and deletes the previous one, and
can also put the time in your name or bio from a template such as `Vex {time}`. Toggle it from any chat with
`.profile on|off`, `.name on|off`, `.bio on|off`, `.name set ...`, `.bio set ...` and `.clock`.

Raise `events.StopPropagation` inside a handler to stop the handlers registered after it.

Message and Dialog objects
--------------------------

`Message` (returned by sends, iterators and events):

| Attribute or method | Description |
|---|---|
| `id`, `date`, `text`, `raw_text` | Basic fields |
| `chat_id`, `sender_id` | Numeric ids |
| `is_private`, `is_group`, `is_channel`, `is_reply`, `reply_to_msg_id`, `out` | Flags |
| `media`, `photo`, `document`, `file_name` | Media access |
| `chat`, `sender`, `await get_chat()`, `await get_sender()`, `await get_input_chat()` | Related entities |
| `await reply(...)`, `await respond(...)` | Reply to it, or send to the same chat |
| `await edit(...)`, `await delete()`, `await pin()`, `await mark_read()` | Actions |
| `await forward_to(entity)`, `await get_reply_message()`, `await download_media(file)` | More actions |
| `to_dict()`, `stringify()` | Inspect the raw data |

`Dialog` (from `iter_dialogs`): `id`, `name`, `title`, `entity`, `message`, `unread_count`, `pinned`,
`is_user`, `is_group`, `is_channel`, `input_entity`, `await send_message(...)`.

Raw API
-------

Every API method is available in `pyeitaa.functions` and every constructor in `pyeitaa.types`.
The full list with parameters is in [docs/API_REFERENCE.md](docs/API_REFERENCE.md).

```python
from pyeitaa import functions, types

full = await client(functions.users.GetFullUserRequest(id=types.InputUserSelf()))
await client(functions.account.UpdateProfileRequest(about="Made with EitaaPy"))
contacts = await client(functions.contacts.GetContactsRequest(hash=0))
```

Every TL object supports `to_dict()`, `to_json()`, `stringify()` and `bytes(obj)`.

Sessions
--------

| Session | Usage |
|---|---|
| SQLite (default) | `EitaaClient("name")` stores `name.session` |
| Memory | `EitaaClient(MemorySession())` or `EitaaClient(None)`, nothing written to disk |
| String | `EitaaClient(StringSession(text))`; `client.session.save()` returns a portable string |

Keep session files and strings private: they give full access to the account.

Errors
------

Server errors become typed exceptions in `pyeitaa.errors`:

```python
from pyeitaa import errors

try:
    await client.send_message("@someone", "hi")
except errors.FloodWaitError as e:
    print("wait", e.seconds, "seconds")
except errors.UsernameNotOccupiedError:
    print("no such user")
except errors.RPCError as e:
    print(e.code, e.message)
```

Common ones: `FloodWaitError`, `SessionPasswordNeededError`, `PhoneCodeInvalidError`, `PasswordHashInvalidError`,
`UsernameNotOccupiedError`, `ChatWriteForbiddenError`, `UserIsBlockedError`, `AuthKeyUnregisteredError`.

How it works
------------

* Requests are HTTPS POSTs to `https://<server>.eitaa.ir/eitaa/`, wrapping the serialized method in
  `eitaaObject {token, imei, packed_data, layer, flags}`. The official Android app uses the same scheme.
* The authorization `token` from `auth.authorization` is refreshed automatically when it expires.
* Uploads and downloads use their own server pools.
* Eitaa offers no push socket to third party clients; the official apps poll every 35 seconds and rely on
  Firebase notifications. EitaaPy keeps a separate keep-alive connection for updates, polls adaptively,
  follows channels with `getChannelDifference`, dispatches updates contained in your own requests at once,
  and removes duplicates.

Project layout
--------------

```
pyeitaa/
    client/      EitaaClient and its method groups
    events/      event builders and filters
    tl/          TL runtime, generated functions and types, Message and Dialog wrappers
    network/     keep-alive HTTPS connection and request sender
    sessions/    SQLite, memory and string sessions
    crypto/      SRP, device id and AES helpers
    errors/      typed errors
codegen/         generate.py rebuilds pyeitaa/tl, docs.py rebuilds docs/API_REFERENCE.md
docs/            raw API reference
examples/        runnable examples
tests/           offline tests: python -m unittest discover tests
```

---

<div dir="rtl" align="right">

راهنمای فارسی
-------------

**EitaaPy** یک کتابخانهٔ کامل و تمام‌ناهمگام (asyncio) پایتون برای پیام‌رسان ایتا است که **CipherX** ساخته است.
با آن می‌توانید با حساب کاربری خودتان وارد شوید، پیام بفرستید و دریافت کنید، چت‌ها و فایل‌ها را مدیریت کنید
و همهٔ متدهای API ایتا را مستقیم صدا بزنید. هیچ وابستگی خارجی ندارد و روی ویندوز، لینوکس و مک کار می‌کند.

**ویژگی‌ها**

* همهٔ ۴۴۳ متد و ۱۰۳۸ نوع لایهٔ ۱۳۵ که از اسکیمای رسمی ساخته شده‌اند
* متدهای سطح بالا مثل `send_message`، `send_file`، `iter_dialogs`، `iter_messages`، `download_media`
* هندلر رویداد با فیلتر برای پیام جدید، ویرایش، حذف، خوانده‌شدن و وضعیت کاربر
* دریافت سریع آپدیت‌ها با اتصال جداگانه و زمان‌بندی هوشمند (از ۰٫۳ ثانیه)، خیلی سریع‌تر از چرخهٔ ۳۵ ثانیه‌ای اپ رسمی
* سشن SQLite، حافظه و رشته‌ای
* پشتیبانی از رمز دومرحله‌ای

**نصب**

</div>

```bash
pip install eitaax
```

<div dir="rtl" align="right">

**شروع سریع**: بار اول شماره، کد ورود و در صورت فعال بودن، رمز دومرحله‌ای را می‌پرسد و سشن را در فایل `me.session`
ذخیره می‌کند تا دفعه‌های بعد مستقیم وارد شود.

</div>

```python
from pyeitaa import EitaaClient, events

client = EitaaClient("me")


@client.on(events.NewMessage(incoming=True, pattern=r"^سلام$"))
async def handler(event):
    await event.reply("سلام! 👋")


client.start()
client.run_until_disconnected()
```

<div dir="rtl" align="right">

**کلاینت**

| متد | توضیح |
|---|---|
| `start()` | اتصال و ورود؛ هرچه لازم باشد (شماره، کد، رمز) را می‌پرسد |
| `connect()` / `disconnect()` | باز و بسته کردن اتصال و ذخیرهٔ سشن |
| `run_until_disconnected()` | برنامه را زنده نگه می‌دارد تا هندلرها کار کنند |
| `await client(request)` | فرستادن هر درخواست خام API |
| `with client:` | ورود خودکار در ابتدا و قطع اتصال در پایان |

**ورود و حساب**

| متد | توضیح |
|---|---|
| `is_user_authorized()` | آیا سشن وارد شده است |
| `send_code_request(phone)` | فرستادن کد ورود به شماره |
| `sign_in(phone, code, password=...)` | ورود با کد یا رمز دومرحله‌ای |
| `sign_up(code, first_name)` | ساخت حساب برای شمارهٔ ثبت‌نشده |
| `log_out()` | خروج و حذف سشن |
| `edit_2fa(current_password, new_password)` | تنظیم، تغییر یا حذف رمز دومرحله‌ای |
| `get_me()` | اطلاعات حساب خودتان |

**پیام‌ها**

| متد | توضیح |
|---|---|
| `send_message(entity, text, reply_to=..., silent=...)` | ارسال پیام متنی؛ پیام ارسال‌شده را برمی‌گرداند |
| `edit_message(entity, message_id, text)` | ویرایش پیام |
| `delete_messages(entity, ids, revoke=True)` | حذف پیام، برای همه یا فقط خودتان |
| `forward_messages(entity, ids, from_peer)` | فوروارد پیام از چت دیگر |
| `get_messages(entity, limit, ids=...)` | گرفتن لیست پیام‌ها یا پیام‌های مشخص |
| `iter_messages(entity, limit, search=..., reverse=...)` | پیمایش تاریخچهٔ چت با جستجو |
| `send_read_acknowledge(entity)` | خوانده‌شده کردن پیام‌ها |
| `send_typing(entity)` | نمایش «در حال نوشتن» |
| `pin_message(entity, msg)` / `unpin_message(entity, msg)` | سنجاق کردن و برداشتن سنجاق |

**فایل و رسانه**

| متد | توضیح |
|---|---|
| `send_file(entity, file, caption=..., force_document=...)` | ارسال عکس یا فایل از مسیر، بایت یا فایل باز |
| `upload_file(file)` | آپلود یک‌باره برای استفادهٔ چندباره |
| `download_media(message, file)` | دانلود رسانهٔ یک پیام |
| `download_file(location, file)` | دانلود هر فایل با لوکیشن آن |
| `download_profile_photo(entity, file)` | دانلود عکس پروفایل |

**چت‌ها و کاربران**

| متد | توضیح |
|---|---|
| `iter_dialogs()` / `get_dialogs()` | لیست چت‌ها با تعداد پیام‌های نخوانده |
| `get_entity(entity)` | اطلاعات کامل کاربر، گروه یا کانال با آیدی، یوزرنیم، شماره یا لینک |
| `get_input_entity(peer)` / `get_peer_id(peer)` | تبدیل به InputPeer یا آیدی عددی |
| `get_full_user(user)` | اطلاعات کامل کاربر همراه بیو |
| `iter_participants(entity)` / `get_participants(entity)` | اعضای گروه یا کانال |
| `join_channel(entity)` / `join_by_link(link)` / `leave_channel(entity)` | عضویت و خروج |

**رویدادها**

| رویداد | کاربرد |
|---|---|
| `events.NewMessage` | پیام جدید؛ فیلترهای `incoming`، `outgoing`، `chats`، `from_users`، `pattern`، `func` |
| `events.MessageEdited` | پیام ویرایش‌شده |
| `events.MessageDeleted` | پیام حذف‌شده (`deleted_ids`) |
| `events.MessageRead` | خوانده شدن پیام‌ها |
| `events.UserUpdate` | آنلاین شدن و در حال نوشتن |
| `events.Raw` | هر آپدیت خام |

داخل هندلر: `event.text`، `event.chat_id`، `event.sender_id`، `event.message`، `event.pattern_match`
و متدهای `reply`، `respond`، `edit`، `delete` و `get_sender`.

**نمونه: دستور از طرف خود صاحب حساب**

</div>

```python
@client.on(events.NewMessage(outgoing=True, pattern=r"^\.ping$"))
async def ping(event):
    await event.edit("pong")
```

<div dir="rtl" align="right">

نمونهٔ کامل این حالت در `examples/owner_commands.py` است.

**کپی خودکار کانال**: `examples/channel_copier.py` هر پست جدید کانال(های) مبدا را دانلود و دوباره در کانال شما منتشر
می‌کند؛ آیدی‌ها، لینک‌ها و هشتگ‌ها را حذف و آیدی کانال شما را زیر کپشن می‌گذارد. آلبوم‌ها، ویرایش و حذف هم همگام می‌شوند.

**ساعت زنده پروفایل**: `examples/live_clock.py` هر دقیقه دقیقاً سر ثانیهٔ صفر، ساعت تهران را با فونت متفاوت روی عکس
می‌نویسد، عکس پروفایل را عوض و عکس قبلی را حذف می‌کند. ساعت در اسم و بیو هم با قالب دلخواه مثل `Vex {time}` قرار
می‌گیرد. کنترل با دستورهای `.profile on|off`، `.name on|off`، `.bio on|off`، `.name set ...`، `.bio set ...` و `.clock`.

**API خام**: همهٔ متدها در `pyeitaa.functions` و همهٔ نوع‌ها در `pyeitaa.types` هستند. فهرست کامل با پارامترها
در [docs/API_REFERENCE.md](docs/API_REFERENCE.md) آمده است.

</div>

```python
from pyeitaa import functions, types

await client(functions.account.UpdateProfileRequest(about="ساخته‌شده با EitaaPy"))
```

<div dir="rtl" align="right">

**سشن‌ها**: پیش‌فرض فایل SQLite است؛ `MemorySession()` چیزی روی دیسک نمی‌نویسد و `StringSession` یک رشتهٔ قابل
انتقال می‌دهد. فایل یا رشتهٔ سشن دسترسی کامل به حساب می‌دهد؛ آن را با کسی به اشتراک نگذارید.

**خطاها**: خطاهای سرور به استثناهای مشخص در `pyeitaa.errors` تبدیل می‌شوند، مثل `FloodWaitError` (با `seconds`)،
`SessionPasswordNeededError` و `PhoneCodeInvalidError`.

**دریافت آپدیت‌ها**: ایتا برای کلاینت‌های غیررسمی سوکت push ندارد و اپ‌های رسمی هر ۳۵ ثانیه چک می‌کنند.
EitaaPy با یک اتصال جداگانه و زمان‌بندی تطبیقی (۰٫۳ تا ۱ ثانیه) آپدیت‌ها را تقریباً لحظه‌ای می‌گیرد و تکراری‌ها را حذف می‌کند.

**توجه**: این پروژه غیررسمی است و ارتباطی با ایتا ندارد. فقط با حساب خودتان و طبق قوانین سرویس استفاده کنید؛
ارسال انبوه و اسپم ممکن است باعث مسدود شدن حساب شود.

</div>

---

Disclaimer
----------

EitaaPy is an unofficial project and is not affiliated with Eitaa. Use it with your own account and follow
the service rules; bulk messaging or spam can get an account banned.

Changelog and contributing
--------------------------

See [CHANGELOG.md](CHANGELOG.md) for release notes and [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

License
-------

MIT © CipherX. See [LICENSE](LICENSE).
