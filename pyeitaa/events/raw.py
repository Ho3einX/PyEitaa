"""Raw: delivers every update untouched."""
from .common import EventBuilder


class Raw(EventBuilder):
    def __init__(self, types=None, *, func=None):
        super().__init__(func=func)
        if types is None:
            self.types = None
        elif isinstance(types, type):
            self.types = (types,)
        else:
            self.types = tuple(types)

    @classmethod
    def build(cls, update, others=None, self_id=None):
        return update

    def filter(self, event):
        if self.types is not None and not isinstance(event, self.types):
            return False
        if self.func is not None:
            return bool(self.func(event))
        return True
