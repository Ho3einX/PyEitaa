"""All errors the library can raise."""
from .common import (ReadCancelledError, TypeNotFoundError, InvalidBufferError, TransportError,
                     AuthKeyNotFound, TokenRefreshError)
from .rpcbaseerrors import (RPCError, InvalidDCError, BadRequestError, UnauthorizedError, ForbiddenError,
                            NotFoundError, AuthKeyError, FloodError, ServerError, TimedOutError, BASE_ERRORS)
from .rpcerrorlist import *
from .rpcerrorlist import rpc_errors_dict, rpc_errors_re


def rpc_message_to_error(code, text, request=None):
    """Turn a server error into the most specific exception class available."""
    cls = rpc_errors_dict.get(text)
    if cls is not None:
        return cls(request=request, message=text, code=code)
    for pattern, cls in rpc_errors_re:
        match = pattern.match(text or "")
        if match:
            return cls(request=request, capture=match.group(1))
    base = BASE_ERRORS.get(code)
    if base is None:
        base = ServerError if (code or 0) >= 500 else RPCError
    return base(request=request, message=text, code=code)
