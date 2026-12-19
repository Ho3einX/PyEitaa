"""Log in once, then send a message, a file and list the chats."""
from pyeitaa import EitaaClient

client = EitaaClient("me")


async def main():
    me = await client.get_me()
    print("Logged in as", me.first_name)

    await client.send_message("me", "Hello from PyEitaa")
    await client.send_file("me", "photo.jpg", caption="A photo")

    async for dialog in client.iter_dialogs(limit=10):
        print(dialog.id, dialog.name, dialog.unread_count)

    async for message in client.iter_messages("me", limit=5):
        print(message.id, message.text)


with client:
    client.loop.run_until_complete(main())
