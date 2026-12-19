"""Base classes for errors returned by the server: error code:int text:string."""


class RPCError(Exception):
    code = None
    message = None

    def __init__(self, request=None, message=None, code=None):
        if message is not None:
            self.message = message
        if code is not None:
            self.code = code
        self.request = request
        super().__init__("%s (code %s)%s" % (
            self.message, self.code,
            " caused by %s" % request.__class__.__name__ if request is not None else ""))

    def __reduce__(self):
        return type(self), (self.request, self.message, self.code)


class InvalidDCError(RPCError):
    code = 303
    message = "ERROR_SEE_OTHER"


class BadRequestError(RPCError):
    code = 400
    message = "BAD_REQUEST"


class UnauthorizedError(RPCError):
    code = 401
    message = "UNAUTHORIZED"


class ForbiddenError(RPCError):
    code = 403
    message = "FORBIDDEN"


class NotFoundError(RPCError):
    code = 404
    message = "NOT_FOUND"


class AuthKeyError(RPCError):
    code = 406
    message = "AUTH_KEY"


class FloodError(RPCError):
    code = 420
    message = "FLOOD"


class ServerError(RPCError):
    code = 500
    message = "INTERNAL"


class TimedOutError(RPCError):
    code = 503
    message = "Timeout"


BASE_ERRORS = {
    303: InvalidDCError,
    400: BadRequestError,
    401: UnauthorizedError,
    403: ForbiddenError,
    404: NotFoundError,
    406: AuthKeyError,
    420: FloodError,
    500: ServerError,
    503: TimedOutError,
}
