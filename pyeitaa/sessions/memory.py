"""Session that lives only in memory."""
from .abstract import Session

USER, CHAT, CHANNEL = "user", "chat", "channel"


def _name_of(entity):
    first = getattr(entity, "first_name", None) or ""
    last = getattr(entity, "last_name", None) or ""
    title = getattr(entity, "title", None) or ""
    return (title or ("%s %s" % (first, last))).strip()


class MemorySession(Session):
    def __init__(self):
        self._token = ""
        self._imei = ""
        self._state = None
        self._entities = {}
        self._values = {}

    def get_value(self, key, default=None):
        return self._values.get(key, default)

    def set_value(self, key, value):
        self._values[key] = value

    @property
    def token(self):
        return self._token

    @token.setter
    def token(self, value):
        self._token = value or ""

    @property
    def imei(self):
        return self._imei

    @imei.setter
    def imei(self, value):
        self._imei = value or ""

    def get_update_state(self):
        return self._state

    def set_update_state(self, pts, qts, date, seq):
        self._state = (pts, qts, date, seq)

    @staticmethod
    def _rows_from(tlo):
        rows = []
        users = list(getattr(tlo, "users", None) or ())
        chats = list(getattr(tlo, "chats", None) or ())
        if isinstance(tlo, (list, tuple)):
            for item in tlo:
                name = type(item).__name__
                if name in ("User", "UserEmpty"):
                    users.append(item)
                elif name in ("Chat", "Channel", "ChannelForbidden", "ChatForbidden"):
                    chats.append(item)
        elif type(tlo).__name__ in ("User",):
            users.append(tlo)
        elif type(tlo).__name__ in ("Chat", "Channel"):
            chats.append(tlo)
        for user in users:
            if type(user).__name__ != "User":
                continue
            rows.append((user.id, USER, getattr(user, "access_hash", None) or 0,
                         (getattr(user, "username", None) or "").lower() or None,
                         getattr(user, "phone", None), _name_of(user)))
        for chat in chats:
            kind = CHANNEL if type(chat).__name__.startswith("Channel") else CHAT
            rows.append((chat.id, kind, getattr(chat, "access_hash", None) or 0,
                         (getattr(chat, "username", None) or "").lower() or None, None, _name_of(chat)))
        return rows

    def process_entities(self, tlo):
        for row in self._rows_from(tlo):
            self._store_row(row)

    def _store_row(self, row):
        self._entities[(row[1], row[0])] = row

    def get_entity_rows_by_id(self, entity_id, kind=None):
        if kind is not None:
            return self._entities.get((kind, entity_id))
        for k in (USER, CHANNEL, CHAT):
            row = self._entities.get((k, entity_id))
            if row:
                return row
        return None

    def get_entity_rows_by_username(self, username):
        username = username.lower().lstrip("@")
        for row in self._entities.values():
            if row[3] == username:
                return row
        return None

    def get_entity_rows_by_phone(self, phone):
        phone = "".join(c for c in str(phone) if c.isdigit())
        for row in self._entities.values():
            if row[4] and row[4] == phone:
                return row
        return None
