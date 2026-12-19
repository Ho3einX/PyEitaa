"""
Event handlers.

    @client.on(events.NewMessage(pattern=r"^/start"))
    async def handler(event):
        await event.reply("hello")
"""
from .common import EventBuilder, EventCommon, StopPropagation
from .newmessage import NewMessage
from .messageedited import MessageEdited
from .messagedeleted import MessageDeleted
from .messageread import MessageRead
from .userupdate import UserUpdate
from .raw import Raw


def register(event=None):
    """Decorator that marks a function as a handler, to be added later with client.add_event_handler."""
    if isinstance(event, type):
        event = event()
    elif event is None:
        event = Raw()

    def decorator(callback):
        handlers = getattr(callback, "_pyeitaa_handlers", [])
        handlers.append(event)
        callback._pyeitaa_handlers = handlers
        return callback
    return decorator


def is_handler(callback):
    return hasattr(callback, "_pyeitaa_handlers")


def list_handlers(callback):
    return getattr(callback, "_pyeitaa_handlers", [])


__all__ = ["EventBuilder", "EventCommon", "StopPropagation", "NewMessage", "MessageEdited", "MessageDeleted",
           "MessageRead", "UserUpdate", "Raw", "register", "is_handler", "list_handlers"]
