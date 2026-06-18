from abc import ABC, abstractmethod

from pydantic_extra_types.phone_numbers import PhoneNumber


class PhoneCodeAuthenticatorBase(ABC):
    @abstractmethod
    def send_code(self, phone: PhoneNumber) -> None: ...

    @abstractmethod
    def verify_code(self, phone: PhoneNumber, code: str) -> bool: ...
