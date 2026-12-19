"""Sign in, sign up, two step verification and log out."""
import asyncio
import getpass
import inspect

from .. import errors
from ..crypto import compute_check, generate_imei
from ..tl import functions, types


async def _maybe_await(value):
    return await value if inspect.isawaitable(value) else value


class AuthMethods:

    def start(self, phone=lambda: input("Phone number: "), password=lambda: getpass.getpass("Password: "),
              *, code_callback=None, first_name="New User", last_name="", max_attempts=3):
        """
        Connect and make sure the session is authorized, asking for whatever is missing.
        Works both as `await client.start()` and as plain `client.start()`.
        """
        coroutine = self._start(phone, password, code_callback, first_name, last_name, max_attempts)
        try:
            asyncio.get_running_loop()
        except RuntimeError:
            self.loop.run_until_complete(coroutine)
            return self
        return coroutine

    async def _start(self, phone, password, code_callback, first_name, last_name, max_attempts):
        if not self.is_connected():
            await self.connect()
        if await self.is_user_authorized():
            await self._start_updates()
            return self
        if code_callback is None:
            def code_callback():
                return input("Code: ")
        phone_value = await _maybe_await(phone() if callable(phone) else phone)
        sent = await self.send_code_request(phone_value)
        me = None
        for attempt in range(max_attempts):
            try:
                code = await _maybe_await(code_callback())
                me = await self.sign_in(phone_value, code, phone_code_hash=sent.phone_code_hash)
                break
            except errors.SessionPasswordNeededError:
                for _ in range(max_attempts):
                    try:
                        value = await _maybe_await(password() if callable(password) else password)
                        me = await self.sign_in(password=value)
                        break
                    except errors.PasswordHashInvalidError:
                        if not callable(password):
                            raise
                break
            except (errors.PhoneCodeInvalidError, errors.PhoneCodeEmptyError):
                if attempt == max_attempts - 1:
                    raise
        if isinstance(me, types.auth.AuthorizationSignUpRequired):
            me = await self.sign_up(code, first_name, last_name, phone=phone_value,
                                    phone_code_hash=sent.phone_code_hash)
        await self._start_updates()
        return self

    async def is_user_authorized(self):
        if not self.session.token:
            return False
        try:
            await self.get_me()
            return True
        except errors.UnauthorizedError:
            return False

    async def send_code_request(self, phone):
        """Asks the server to send a login code. Returns types.auth.SentCode."""
        from ..utils import parse_phone
        phone = parse_phone(phone) or phone
        self.session.imei = generate_imei(self.account_number, phone)
        request = functions.auth.SendCodeRequest(phone_number=phone, api_id=self.api_id, api_hash=self.api_hash,
                                                 settings=types.CodeSettings())
        msg_id = self._sender.next_msg_id()
        result = await self(request)
        if isinstance(result, types.Pong):
            result = types.auth.SentCode(type=types.auth.SentCodeTypeSms(length=6),
                                         phone_code_hash=str(msg_id))
        self._phone = phone
        self._phone_code_hash = getattr(result, "phone_code_hash", None)
        return result

    async def sign_in(self, phone=None, code=None, *, password=None, phone_code_hash=None):
        """Sign in with the code, or with the two step password when `password` is given."""
        if password is not None:
            account_password = await self(functions.account.GetPasswordRequest())
            check = compute_check(password, _as_dict(account_password))
            result = await self(functions.auth.CheckPasswordRequest(password=types.InputCheckPasswordSRP(**check)))
        else:
            from ..utils import parse_phone
            phone = parse_phone(phone or getattr(self, "_phone", "")) or phone
            result = await self(functions.auth.SignInRequest(
                phone_number=phone, phone_code_hash=phone_code_hash or getattr(self, "_phone_code_hash", ""),
                phone_code=str(code)))
        return self._on_login(result)

    async def sign_up(self, code, first_name, last_name="", *, phone=None, phone_code_hash=None):
        result = await self(functions.auth.SignUpRequest(
            phone_number=phone or self._phone, phone_code_hash=phone_code_hash or self._phone_code_hash,
            phone_code=str(code), first_name=first_name, last_name=last_name, app_info=self._app_info()))
        return self._on_login(result)

    def _on_login(self, result):
        if isinstance(result, types.auth.Authorization):
            if getattr(result, "token", None):
                self.session.token = result.token
            user = result.user
            if isinstance(user, types.User):
                self._self_id, self._self_user = user.id, user
            return user
        return result

    async def log_out(self):
        try:
            await self(functions.auth.LogOutRequest())
        except errors.RPCError:
            return False
        finally:
            self.session.token = ""
            self._self_id = self._self_user = None
        return True

    async def edit_2fa(self, current_password=None, new_password=None, *, hint="", email=None):
        """Set, change or remove the two step password."""
        from ..crypto import compute_digest
        import os
        account_password = await self(functions.account.GetPasswordRequest())
        check = types.InputCheckPasswordEmpty()
        if current_password:
            check = types.InputCheckPasswordSRP(**compute_check(current_password, _as_dict(account_password)))
        if new_password:
            algo = account_password.new_algo
            algo = types.PasswordKdfAlgoSHA256SHA256PBKDF2HMACSHA512iter100000SHA256ModPow(
                salt1=algo.salt1 + os.urandom(32), salt2=algo.salt2, g=algo.g, p=algo.p)
            new_settings = types.account.PasswordInputSettings(
                new_algo=algo, new_password_hash=compute_digest(new_password, _as_dict(algo)), hint=hint,
                email=email)
        else:
            new_settings = types.account.PasswordInputSettings(
                new_algo=types.PasswordKdfAlgoUnknown(), new_password_hash=b"", hint="")
        return await self(functions.account.UpdatePasswordSettingsRequest(password=check, new_settings=new_settings))


def _as_dict(obj):
    if isinstance(obj, dict):
        return obj
    result = {"_": obj.QUALNAME}
    for py_name, tl_name, _tl_type in obj._PARAMS:
        value = getattr(obj, py_name, None)
        if hasattr(value, "_PARAMS"):
            value = _as_dict(value)
        result[tl_name] = value
    return result
