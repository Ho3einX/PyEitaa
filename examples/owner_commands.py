"""
Listens only to messages written by the account owner (from this script's account,
on any device) and answers instantly.

Send these from your phone or any other Eitaa app, in any chat:

    .ping              replies with the round trip time
    .id                shows the chat id and, on a reply, the replied user's id
    .time              current time
    .echo some text    repeats the text
    .del               deletes the command and the replied message

The command message is edited in place, so the script never reacts to its own output.

Run with the fast HTTP mode (default) or the real time TCP mode:

    python owner_commands.py
    python owner_commands.py tcp
"""
import datetime
import logging
import sys
import time

from pyeitaa import EitaaClient, events

logging.basicConfig(level=logging.WARNING, format="%(asctime)s %(levelname)s %(message)s")

MODE = sys.argv[1] if len(sys.argv) > 1 else "http"

if MODE == "tcp":
    client = EitaaClient("owner_tcp", connection="tcp")
else:
    client = EitaaClient("owner", updates_interval=0.6, fast_updates_interval=0.25)


@client.on(events.NewMessage(outgoing=True, pattern=r"^\.ping$"))
async def ping(event):
    started = time.perf_counter()
    await event.edit("pong")
    elapsed = (time.perf_counter() - started) * 1000
    await event.edit("pong  %.0f ms" % elapsed)


@client.on(events.NewMessage(outgoing=True, pattern=r"^\.id$"))
async def show_id(event):
    lines = ["chat: %s" % event.chat_id]
    replied = await event.message.get_reply_message()
    if replied is not None:
        lines.append("user: %s" % replied.sender_id)
        lines.append("message: %s" % replied.id)
    await event.edit("\n".join(lines))


@client.on(events.NewMessage(outgoing=True, pattern=r"^\.time$"))
async def show_time(event):
    await event.edit(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))


@client.on(events.NewMessage(outgoing=True, pattern=r"^\.echo\s+(.+)$"))
async def echo(event):
    await event.edit(event.pattern_match.group(1))


@client.on(events.NewMessage(outgoing=True, pattern=r"^\.del$"))
async def delete(event):
    ids = [event.message.id]
    if event.message.reply_to_msg_id:
        ids.append(event.message.reply_to_msg_id)
    await client.delete_messages(event.chat_id, ids)


@client.on(events.NewMessage(outgoing=True))
async def log_everything(event):
    print("[%s] me -> %s: %s" % (datetime.datetime.now().strftime("%H:%M:%S"), event.chat_id, event.text))


async def announce():
    me = await client.get_me()
    print("Listening for messages from %s (%s) in %s mode. Press Ctrl+C to stop." % (
        me.first_name, me.id, MODE))


client.start()
client.loop.run_until_complete(announce())
client.run_until_disconnected()
