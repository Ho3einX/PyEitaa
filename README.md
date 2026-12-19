PyEitaa
=======

An asyncio Python library for the Eitaa messenger API, with no third party dependencies.

* Every one of the 454 API methods and 1038 types of layer 135, generated from the official schema
* High level helpers: `send_message`, `send_file`, `iter_dialogs`, `iter_messages`, `download_media` and more
* Event handlers with filters: `events.NewMessage`, `MessageEdited`, `MessageDeleted`, `MessageRead`, `UserUpdate`, `Raw`
* Near real time updates over a dedicated keep-alive connection
* SQLite, memory and string sessions
* Two step verification (SRP) built in

Installation
------------

```
pip install git+https://github.com/Ho3einX/PyEitaa
```

Python 3.9 or newer is required.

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

`client.start()` asks for the phone number, the login code and, when enabled, the two step password.
The session is saved to `me.session`, so the next run logs in directly.

Sending messages and files
--------------------------

```python
async def main():
    await client.send_message("me", "Hello")
    await client.send_message("@username", "Hi", reply_to=123, silent=True)
    await client.send_file("me", "photo.jpg", caption="A photo")
    await client.send_file("me", "report.pdf", force_document=True)

    message = await client.send_message("me", "edit me")
    await message.edit("edited")
    await message.delete()

with client:
    client.loop.run_until_complete(main())
```

Reading chats
-------------

```python
async for dialog in client.iter_dialogs(limit=20):
    print(dialog.id, dialog.name, dialog.unread_count)

async for message in client.iter_messages("@channel", limit=50):
    print(message.id, message.sender_id, message.text)
    if message.photo:
        await message.download_media("downloads/")

users = await client.get_participants("@group", limit=200)
```

Events
------

| Event | Fires on |
|---|---|
| `events.NewMessage(incoming, outgoing, chats, from_users, pattern, forwards, func)` | new messages |
| `events.MessageEdited(...)` | edited messages, same filters as NewMessage |
| `events.MessageDeleted(chats)` | deleted messages |
| `events.MessageRead(inbox)` | read receipts |
| `events.UserUpdate()` | online status and typing |
| `events.Raw(types=...)` | any raw update |

Inside a handler: `event.text`, `event.chat_id`, `event.sender_id`, `event.message`, `event.pattern_match`,
`await event.reply(...)`, `await event.respond(...)`, `await event.get_sender()`.
Raise `events.StopPropagation` to stop the remaining handlers.

Raw API
-------

Every method lives in `pyeitaa.functions`, every constructor in `pyeitaa.types`:

```python
from pyeitaa import functions, types

result = await client(functions.messages.GetDialogsRequest(
    offset_date=0, offset_id=0, offset_peer=types.InputPeerEmpty(), limit=20, hash=0))

await client(functions.account.UpdateProfileRequest(about="Made with PyEitaa"))
```

Objects support `to_dict()`, `to_json()`, `stringify()` and `bytes(obj)`.

Errors
------

Server errors are raised as specific exceptions from `pyeitaa.errors`:

```python
from pyeitaa import errors

try:
    await client.send_message("@someone", "hi")
except errors.FloodWaitError as e:
    print("wait", e.seconds)
except errors.UsernameNotOccupiedError:
    print("no such user")
except errors.RPCError as e:
    print(e.code, e.message)
```

Real time mode (TCP)
--------------------

The official Android app talks MTProto 2.0 over a persistent TCP socket to `2.189.58.63:443`. The server
pushes every update down that socket the moment it happens. PyEitaa implements the same channel:

```python
client = EitaaClient("me_tcp", connection="tcp")
```

* obfuscated transport with intermediate framing
* auth key exchange (req_pq_multi, RSA with the app's three server keys, Diffie-Hellman)
* MTProto 2.0 encryption (SHA-256 msg_key, AES-256-IGE), containers, gzip, acks, salts, time sync
* automatic reconnection and keep-alive pings
* pushed updates go straight to your event handlers; a slow getDifference poll (every 30 s) only fills gaps

The TCP mode uses the Android app's api_id and its own login, so it needs a separate session file from the
HTTP mode. The server may refuse connections from outside Iran.

For speed install a native AES backend (optional): `pip install tgcrypto` or `pip install cryptography`.

How updates work (HTTP mode)
----------------------------

Eitaa does not offer a push socket to web clients. Its web app polls `updates.getDifference` every
35 seconds, which is why naive clients receive messages late. PyEitaa instead:

1. keeps a dedicated keep-alive HTTPS connection only for updates, so a poll is one round trip;
2. polls adaptively: `fast_updates_interval` (default 0.3 s) right after activity, relaxing towards
   `updates_interval` (default 1 s) when the chat is quiet;
3. dispatches updates found in the answers of your own requests immediately;
4. follows supergroups and channels through `updates.getChannelDifference`;
5. removes duplicates, so every update fires once.

```python
client = EitaaClient("me", updates_interval=1.0, fast_updates_interval=0.3)
```

A push transport can be added without touching handlers by subclassing `UpdateSource`
(see `examples/custom_update_source.py`).

Sessions
--------

* `EitaaClient("name")` saves to `name.session` (SQLite)
* `EitaaClient(MemorySession())` writes nothing to disk
* `EitaaClient(StringSession(text))` loads a portable string; `client.session.save()` returns one

Project layout
--------------

```
pyeitaa/
    client/      EitaaClient and its method groups (auth, messages, dialogs, chats, uploads, downloads, updates)
    events/      event builders and filters
    tl/          TL runtime, generated functions and types, custom Message and Dialog wrappers
    network/     keep-alive HTTPS connection and request sender (token refresh, error mapping)
    sessions/    SQLite, memory and string sessions
    crypto/      SRP password check, device id, AES-IGE and MTProto 2.0 helpers
    errors/      typed server and library errors
codegen/         regenerates pyeitaa/tl from pyeitaa/tl/schema.json
examples/        runnable examples
tests/           offline tests (python -m unittest)
```

Protocol notes
--------------

* Each request is an HTTPS POST to `https://<server>.eitaa.ir/eitaa/` whose body is
  `eitaaObject {token, imei, packed_data, layer=135, flags=128}`; `packed_data` is the serialized method.
* The answer is one plain TL object, either the result or `error {code, text}`.
* Authorization is the `token` returned by `auth.authorization`. On `INVALID_LOGIN` or an expiry notice the
  token is renewed with `eitaaRefreshToken` and the request is repeated.
* Uploads and downloads use their own server pools.

Disclaimer
----------

This is an unofficial project and is not affiliated with Eitaa. Use it with your own account and follow
the service rules; bulk messaging or spam can get an account banned.

License
-------

MIT, see [LICENSE](LICENSE).
