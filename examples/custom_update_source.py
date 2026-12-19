"""Plug an extra update source (for example a push transport) into the client."""
import asyncio

from pyeitaa import EitaaClient, UpdateSource, events, types


class HeartbeatSource(UpdateSource):
    async def run(self):
        while True:
            await asyncio.sleep(60)
            self.emit(types.UpdateUserStatus(user_id=0, status=types.UserStatusOnline(expires=0)))


client = EitaaClient("me")
client.add_update_source(HeartbeatSource(client))


@client.on(events.Raw(types.UpdateUserStatus))
async def status(update):
    print("status update", update)


client.start()
client.run_until_disconnected()
