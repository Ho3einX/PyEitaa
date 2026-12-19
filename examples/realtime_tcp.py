"""Real time updates over the MTProto TCP socket used by the mobile app."""
import logging

from pyeitaa import EitaaClient, events

logging.basicConfig(level=logging.INFO)

client = EitaaClient("me_tcp", connection="tcp")


@client.on(events.NewMessage(incoming=True))
async def on_message(event):
    print(event.chat_id, event.sender_id, event.text)
    if event.message.is_private and event.text.lower() == "ping":
        await event.reply("pong")


client.start()
client.run_until_disconnected()
