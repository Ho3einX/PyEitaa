"""Calling raw API methods directly."""
import asyncio

from pyeitaa import EitaaClient, functions, types


async def main():
    async with EitaaClient("me") as client:
        config = await client(functions.help.GetConfigRequest())
        print(config.me_url_prefix)

        result = await client(functions.contacts.SearchRequest(q="eitaa", limit=10))
        for user in result.users:
            print(user.id, user.first_name)

        await client(functions.messages.SendMessageRequest(peer=types.InputPeerSelf(), message="raw call"))


asyncio.run(main())
