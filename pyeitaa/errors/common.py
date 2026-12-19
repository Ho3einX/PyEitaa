"""Errors raised locally by the library (not by the server)."""


class ReadCancelledError(Exception):
    def __init__(self):
        super().__init__("The read operation was cancelled.")


class TypeNotFoundError(Exception):
    def __init__(self, invalid_constructor_id, remaining=0):
        super().__init__("Could not find a matching constructor id for the TL object 0x%08x (%d bytes left)"
                         % (invalid_constructor_id, remaining))
        self.invalid_constructor_id = invalid_constructor_id
        self.remaining = remaining


class InvalidBufferError(Exception):
    pass


class TransportError(ConnectionError):
    pass


class AuthKeyNotFound(Exception):
    pass


class TokenRefreshError(Exception):
    def __init__(self, result=None):
        super().__init__("The server did not return a new token: %r" % (result,))
        self.result = result
