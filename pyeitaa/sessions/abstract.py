"""Interface every session storage must implement."""
from abc import ABC, abstractmethod


class Session(ABC):

    @property
    @abstractmethod
    def token(self):
        raise NotImplementedError

    @token.setter
    @abstractmethod
    def token(self, value):
        raise NotImplementedError

    @property
    @abstractmethod
    def imei(self):
        raise NotImplementedError

    @imei.setter
    @abstractmethod
    def imei(self, value):
        raise NotImplementedError

    @abstractmethod
    def get_update_state(self):
        raise NotImplementedError

    @abstractmethod
    def set_update_state(self, pts, qts, date, seq):
        raise NotImplementedError

    @abstractmethod
    def process_entities(self, tlo):
        raise NotImplementedError

    @abstractmethod
    def get_entity_rows_by_id(self, entity_id, kind=None):
        raise NotImplementedError

    @abstractmethod
    def get_entity_rows_by_username(self, username):
        raise NotImplementedError

    @abstractmethod
    def get_entity_rows_by_phone(self, phone):
        raise NotImplementedError

    def get_value(self, key, default=None):
        return default

    def set_value(self, key, value):
        pass

    def save(self):
        pass

    def close(self):
        pass

    def delete(self):
        pass
