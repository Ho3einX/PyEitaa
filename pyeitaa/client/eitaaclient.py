"""The client class, assembled from small focused mixins."""
from .auth import AuthMethods
from .baseclient import BaseClient
from .chats import ChatMethods
from .dialogs import DialogMethods
from .downloads import DownloadMethods
from .messages import MessageMethods
from .updates import UpdateMethods
from .uploads import UploadMethods
from .users import UserMethods


class EitaaClient(AuthMethods, MessageMethods, DialogMethods, ChatMethods, UploadMethods, DownloadMethods,
                  UserMethods, UpdateMethods, BaseClient):
    """
    The main entry point.

        from pyeitaa import EitaaClient, events

        client = EitaaClient("me")

        @client.on(events.NewMessage(incoming=True, pattern=r"(?i)^ping$"))
        async def pong(event):
            await event.reply("pong")

        client.start()
        client.run_until_disconnected()

    Every raw API method is available too:

        from pyeitaa.tl import functions
        await client(functions.messages.GetDialogsRequest(...))
    """
