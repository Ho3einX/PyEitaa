"""Small helpers shared across the library."""
import asyncio
import os
import struct


def generate_random_long(signed=True):
    return struct.unpack("<q" if signed else "<Q", os.urandom(8))[0]


def ensure_parent_dir_exists(path):
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)


def get_running_loop():
    try:
        return asyncio.get_running_loop()
    except RuntimeError:
        return None


class TotalList(list):
    """A list that also carries the total count reported by the server."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.total = 0

    def __str__(self):
        return "[%s, total=%d]" % (", ".join(str(x) for x in self), self.total)

    __repr__ = __str__
