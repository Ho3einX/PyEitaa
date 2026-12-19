"""Replies to every private message in real time."""
from pyeitaa import EitaaClient, events

client = EitaaClient("me", updates_interval=1.0, fast_updates_interval=0.3)


@client.on(events.NewMessage(incoming=True))
async def echo(event):
    if event.message.is_private:
        await event.reply(event.text)


@client.on(events.NewMessage(pattern=r"(?i)^/ping$"))
async def ping(event):
    await event.respond("pong")


@client.on(events.MessageDeleted)
async def deleted(event):
    print("Deleted:", event.deleted_ids)


client.start()
client.run_until_disconnected()
