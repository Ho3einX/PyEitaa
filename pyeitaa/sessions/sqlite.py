"""Session stored in a SQLite file (name.session), using only the standard library."""
import os
import sqlite3

from .memory import MemorySession

EXTENSION = ".session"
VERSION = 1


class SQLiteSession(MemorySession):
    def __init__(self, session_id=None):
        super().__init__()
        self.filename = ":memory:"
        if session_id:
            self.filename = session_id if session_id.endswith(EXTENSION) else session_id + EXTENSION
        self._conn = None
        cursor = self._cursor()
        cursor.execute("create table if not exists version (version integer primary key)")
        cursor.execute("create table if not exists auth (id integer primary key check (id = 1), token text, imei text)")
        cursor.execute("create table if not exists update_state (id integer primary key check (id = 1),"
                       " pts integer, qts integer, date integer, seq integer)")
        cursor.execute("create table if not exists entities (id integer, kind text, hash integer, username text,"
                       " phone text, name text, primary key (id, kind))")
        cursor.execute("create table if not exists kv (key text primary key, value text)")
        cursor.execute("insert or ignore into version values (?)", (VERSION,))
        for key, value in cursor.execute("select key, value from kv").fetchall():
            self._values[key] = value
        row = cursor.execute("select token, imei from auth where id = 1").fetchone()
        if row:
            self._token, self._imei = row[0] or "", row[1] or ""
        state = cursor.execute("select pts, qts, date, seq from update_state where id = 1").fetchone()
        if state:
            self._state = tuple(state)
        self._conn.commit()

    def _cursor(self):
        if self._conn is None:
            self._conn = sqlite3.connect(self.filename, check_same_thread=False)
        return self._conn.cursor()

    def _save_auth(self):
        self._cursor().execute("insert or replace into auth values (1, ?, ?)", (self._token, self._imei))
        self._conn.commit()

    @MemorySession.token.setter
    def token(self, value):
        self._token = value or ""
        self._save_auth()

    @MemorySession.imei.setter
    def imei(self, value):
        self._imei = value or ""
        self._save_auth()

    def set_value(self, key, value):
        super().set_value(key, value)
        self._cursor().execute("insert or replace into kv values (?, ?)", (key, value))
        self._conn.commit()

    def set_update_state(self, pts, qts, date, seq):
        super().set_update_state(pts, qts, date, seq)
        self._cursor().execute("insert or replace into update_state values (1, ?, ?, ?, ?)", (pts, qts, date, seq))
        self._conn.commit()

    def _store_row(self, row):
        self._cursor().execute("insert or replace into entities values (?, ?, ?, ?, ?, ?)", row)

    def process_entities(self, tlo):
        super().process_entities(tlo)
        self._conn.commit()

    def get_entity_rows_by_id(self, entity_id, kind=None):
        cursor = self._cursor()
        if kind:
            return cursor.execute("select * from entities where id = ? and kind = ?", (entity_id, kind)).fetchone()
        return cursor.execute("select * from entities where id = ? order by kind desc", (entity_id,)).fetchone()

    def get_entity_rows_by_username(self, username):
        return self._cursor().execute("select * from entities where username = ?",
                                      (username.lower().lstrip("@"),)).fetchone()

    def get_entity_rows_by_phone(self, phone):
        phone = "".join(c for c in str(phone) if c.isdigit())
        return self._cursor().execute("select * from entities where phone = ?", (phone,)).fetchone()

    def save(self):
        if self._conn is not None:
            self._conn.commit()

    def close(self):
        if self._conn is not None:
            self._conn.commit()
            self._conn.close()
            self._conn = None

    def delete(self):
        self.close()
        if self.filename != ":memory:" and os.path.exists(self.filename):
            os.remove(self.filename)
