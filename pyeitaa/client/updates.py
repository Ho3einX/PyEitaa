"""
Real time update engine.

How Eitaa delivers updates
    The web client has no push socket: its WebSocket transport is an empty
    stub and long polling (http_wait) is disabled. It only polls
    updates.getDifference on a timer taken from help.getConfig
    (schedule_period_foreground_ms, currently 35000 ms), which is why the
    official web client and a naive loop feel slow.

What this engine does instead
    1. A dedicated keep-alive HTTPS socket ("updates" channel), so each poll is
       a single round trip on an already open TLS connection and never waits
       behind uploads or normal requests.
    2. Adaptive polling: `fast_interval` right after activity, slowly relaxing
       to `idle_interval`, so a conversation feels instant without hammering
       the server while idle.
    3. Updates contained in the answer of any request you make are dispatched
       immediately, without waiting for the next poll.
    4. Per channel differences for supergroups and channels
       (updateChannelTooLong), with their own pts.
    5. De-duplication, so an update seen in a result and again in a poll fires
       only once.
    6. A pluggable source: subclass UpdateSource to plug a push transport in
       without touching handlers.
"""
import asyncio
import collections
import inspect
import time

from .. import errors, events as event_module, utils
from ..tl import functions, types
from ..tl.types import updates as update_types


class UpdateSource:
    """Something that produces raw updates. Override run() and call self.emit(update, users, chats)."""

    def __init__(self, client):
        self.client = client

    def emit(self, update, users=(), chats=()):
        self.client._queue_update(update, users, chats)

    async def run(self):
        raise NotImplementedError


class DifferencePoller(UpdateSource):
    def __init__(self, client, fast_interval=0.4, idle_interval=None, warmup=20.0):
        super().__init__(client)
        self.fast_interval = fast_interval
        self.idle_interval = idle_interval if idle_interval is not None else max(client.updates_interval, 0.5)
        self.warmup = warmup
        self.last_activity = 0.0
        self.channel_pts = {}

    def current_interval(self):
        idle_for = time.monotonic() - self.last_activity
        if idle_for >= self.warmup:
            return self.idle_interval
        ratio = idle_for / self.warmup
        return self.fast_interval + (self.idle_interval - self.fast_interval) * ratio

    async def _initial_state(self):
        stored = self.client.session.get_update_state()
        if stored and stored[0]:
            return list(stored)
        state = await self.client._call(functions.updates.GetStateRequest(), channel="updates")
        self.client.session.set_update_state(state.pts, state.qts, state.date, state.seq)
        return [state.pts, state.qts, state.date, state.seq]

    async def run(self):
        pts, qts, date, seq = await self._initial_state()
        failures = 0
        while True:
            try:
                got_any, pts, qts, date, seq = await self._poll(pts, qts, date, seq)
                failures = 0
                if got_any:
                    self.last_activity = time.monotonic()
                    continue
            except asyncio.CancelledError:
                raise
            except errors.UnauthorizedError:
                self.client._log.error("Update loop stopped: session is not authorized")
                return
            except Exception as exc:
                failures += 1
                self.client._log.warning("Update poll failed (%s), retrying", exc)
                await asyncio.sleep(min(30, 2 ** failures))
                continue
            await asyncio.sleep(self.current_interval())

    async def _poll(self, pts, qts, date, seq):
        diff = await self.client._call(
            functions.updates.GetDifferenceRequest(pts=pts, date=date, qts=qts), channel="updates")
        got_any = False
        if isinstance(diff, update_types.DifferenceEmpty):
            date, seq = diff.date, diff.seq
        elif isinstance(diff, update_types.DifferenceTooLong):
            pts = diff.pts
            got_any = True
        elif isinstance(diff, (update_types.Difference, update_types.DifferenceSlice)):
            for message in diff.new_messages:
                self.emit(types.UpdateNewMessage(message=message, pts=0, pts_count=0), diff.users, diff.chats)
                got_any = True
            for update in diff.other_updates:
                if isinstance(update, types.UpdateChannelTooLong):
                    await self._channel_difference(update.channel_id, update.pts)
                else:
                    self.emit(update, diff.users, diff.chats)
                got_any = True
            state = diff.state if isinstance(diff, update_types.Difference) else diff.intermediate_state
            pts, qts, date, seq = state.pts, state.qts, state.date, state.seq
        self.client.session.set_update_state(pts, qts, date, seq)
        return got_any, pts, qts, date, seq

    async def _channel_difference(self, channel_id, hinted_pts=None):
        try:
            input_peer = await self.client.get_input_entity(
                utils.get_peer_id(types.PeerChannel(channel_id=channel_id)))
        except ValueError:
            return
        channel = utils.get_input_channel(input_peer)
        pts = self.channel_pts.get(channel_id) or hinted_pts or 1
        while True:
            diff = await self.client._call(functions.updates.GetChannelDifferenceRequest(
                channel=channel, filter=types.ChannelMessagesFilterEmpty(), pts=pts, limit=100, force=True),
                channel="updates")
            if isinstance(diff, update_types.ChannelDifferenceEmpty):
                self.channel_pts[channel_id] = diff.pts
                return
            if isinstance(diff, update_types.ChannelDifferenceTooLong):
                for message in diff.messages:
                    self.emit(types.UpdateNewChannelMessage(message=message, pts=0, pts_count=0),
                              diff.users, diff.chats)
                self.channel_pts[channel_id] = getattr(diff.dialog, "pts", pts) or pts
                return
            for message in diff.new_messages:
                self.emit(types.UpdateNewChannelMessage(message=message, pts=0, pts_count=0), diff.users, diff.chats)
            for update in diff.other_updates:
                self.emit(update, diff.users, diff.chats)
            pts = self.channel_pts[channel_id] = diff.pts
            if diff.final:
                return


class UpdateMethods:

    def _init_updates(self):
        self._event_builders = []
        self._update_queue = None
        self._update_tasks = []
        self._update_sources = []
        self._seen = collections.OrderedDict()
        self._disconnected = None
        self._poller = None

    def on(self, event=None):
        """Decorator: @client.on(events.NewMessage(pattern="hi"))"""
        def decorator(callback):
            self.add_event_handler(callback, event)
            return callback
        return decorator

    def add_event_handler(self, callback, event=None):
        builders = event_module.list_handlers(callback)
        if builders and event is None:
            for builder in builders:
                self._event_builders.append((builder, callback))
            return
        if isinstance(event, type):
            event = event()
        elif event is None:
            event = event_module.Raw()
        self._event_builders.append((event, callback))

    def remove_event_handler(self, callback, event=None):
        before = len(self._event_builders)
        self._event_builders = [(e, c) for e, c in self._event_builders
                                if not (c is callback and (event is None or isinstance(e, event)))]
        return before - len(self._event_builders)

    def list_event_handlers(self):
        return [(c, e) for e, c in self._event_builders]

    def add_update_source(self, source):
        """Register an extra UpdateSource (for example a push transport)."""
        self._update_sources.append(source)
        if self._update_queue is not None:
            self._update_tasks.append(self.loop.create_task(source.run()))

    async def _start_updates(self):
        if not self.receive_updates or self._update_queue is not None:
            return
        self._update_queue = asyncio.Queue()
        self._disconnected = asyncio.get_running_loop().create_future()
        await self.get_me()
        self._poller = DifferencePoller(self, fast_interval=self.fast_updates_interval,
                                        idle_interval=self.updates_interval)
        sources = [self._poller] + list(self._update_sources)
        self._update_tasks = [asyncio.ensure_future(s.run()) for s in sources]
        self._update_tasks.append(asyncio.ensure_future(self._dispatch_loop()))

    async def _stop_updates(self):
        for task in self._update_tasks:
            task.cancel()
        for task in self._update_tasks:
            try:
                await task
            except (asyncio.CancelledError, Exception):
                pass
        self._update_tasks = []
        self._update_queue = None
        if self._disconnected is not None and not self._disconnected.done():
            self._disconnected.set_result(None)

    def _queue_update(self, update, users=(), chats=()):
        if self._update_queue is None:
            return
        key = _dedup_key(update)
        if key is not None:
            if key in self._seen:
                return
            self._seen[key] = True
            if len(self._seen) > 5000:
                self._seen.popitem(last=False)
        if users or chats:
            self._process_entities(_Bag(users, chats))
        self._update_queue.put_nowait(update)

    def _feed_result_updates(self, result):
        if self._update_queue is None:
            return
        if isinstance(result, (types.Updates, types.UpdatesCombined)):
            for update in result.updates:
                if not isinstance(update, types.UpdateMessageID):
                    self._queue_update(update, result.users, result.chats)
        elif isinstance(result, types.UpdateShort):
            self._queue_update(result.update)
        elif isinstance(result, (types.UpdateShortMessage, types.UpdateShortChatMessage)):
            self._queue_update(result)
        elif isinstance(result, types.UpdatesTooLong):
            pass

    async def _dispatch_loop(self):
        while True:
            update = await self._update_queue.get()
            try:
                await self._dispatch_update(update)
            except Exception:
                self._log.exception("Unhandled exception while dispatching an update")

    async def _dispatch_update(self, update):
        for builder, callback in list(self._event_builders):
            event = builder.build(update, self_id=self._self_id)
            if event is None:
                continue
            if hasattr(event, "_set_client"):
                event._set_client(self)
                event.original_update = update
            await builder.resolve(self)
            if not builder.filter(event):
                continue
            try:
                result = callback(event)
                if inspect.isawaitable(result):
                    await result
            except event_module.StopPropagation:
                break
            except Exception:
                self._log.exception("Unhandled exception in event handler %s", getattr(callback, "__name__", callback))

    async def catch_up(self):
        """Force one immediate poll."""
        poller = getattr(self, "_poller", None)
        if poller is not None:
            poller.last_activity = time.monotonic()
            await poller._poll(*self.session.get_update_state())

    def run_until_disconnected(self):
        """Block until disconnect() is called. Works with or without a running loop."""
        if self.loop.is_running():
            return self._run_until_disconnected()
        try:
            return self.loop.run_until_complete(self._run_until_disconnected())
        except KeyboardInterrupt:
            pass
        finally:
            self.loop.run_until_complete(self.disconnect())

    async def _run_until_disconnected(self):
        await self._start_updates()
        if self._disconnected is not None:
            await self._disconnected


class _Bag:
    def __init__(self, users, chats):
        self.users = list(users or [])
        self.chats = list(chats or [])


def _dedup_key(update):
    message = getattr(update, "message", None)
    if isinstance(message, types.Message) and isinstance(update, (types.UpdateNewMessage,
                                                                   types.UpdateNewChannelMessage)):
        return ("new", utils.get_peer_id(message.peer_id), message.id)
    if isinstance(message, types.Message) and isinstance(update, (types.UpdateEditMessage,
                                                                   types.UpdateEditChannelMessage)):
        return ("edit", utils.get_peer_id(message.peer_id), message.id, message.edit_date)
    if isinstance(update, types.UpdateShortMessage):
        return ("new", update.user_id, update.id)
    if isinstance(update, types.UpdateShortChatMessage):
        return ("new", -update.chat_id, update.id)
    if isinstance(update, types.UpdateDeleteMessages):
        return ("del", tuple(update.messages))
    return None
