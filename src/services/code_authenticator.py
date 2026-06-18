import datetime
from datetime import UTC
from secrets import randbelow

from pydantic_extra_types.phone_numbers import PhoneNumber

from src.core.settings import settings
from src.dependencies.services import code_authenticator_factory
from src.services.base.authenticator import PhoneCodeAuthenticatorBase


class InMemoryPhoneCodeAuthenticator(PhoneCodeAuthenticatorBase):
    def __init__(self, ttl_seconds: int) -> None:
        self._ttl_seconds = ttl_seconds
        self._codes: dict[PhoneNumber, tuple[str, datetime.datetime]] = {}

    def send_code(self, phone: PhoneNumber) -> None:
        code = f"{randbelow(1_000_000):06d}"
        expires = datetime.datetime.now(UTC) + datetime.timedelta(
            seconds=self._ttl_seconds
        )
        self._codes[phone] = (code, expires)
        print(f"[SMS] phone={phone}, code={code}")

    def verify_code(self, phone: PhoneNumber, code: str) -> bool:
        stored_code = self._codes.get(phone)
        if not stored_code:
            return False

        expected_code, expires = stored_code

        if expires < datetime.datetime.now(UTC):
            self._codes.pop(phone, None)
            return False

        if expected_code != code:
            return False

        self._codes.pop(phone, None)
        return True


code_authenticator = InMemoryPhoneCodeAuthenticator(ttl_seconds=settings.ttl_seconds)