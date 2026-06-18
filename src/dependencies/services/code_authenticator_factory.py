from functools import lru_cache

from src.core.settings import settings
from src.dependencies.registrator import add_factory_to_mapper
from src.services.base.authenticator import PhoneCodeAuthenticatorBase
from src.services.code_authenticator import InMemoryPhoneCodeAuthenticator, code_authenticator


@add_factory_to_mapper(PhoneCodeAuthenticatorBase)
@lru_cache
def create_code_authenticator() -> PhoneCodeAuthenticatorBase:
    return code_authenticator
