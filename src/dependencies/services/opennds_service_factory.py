from functools import lru_cache

from src.dependencies.registrator import add_factory_to_mapper
from src.services.base.captive import CaptiveAuthenticatorServiceBase
from src.services.opennds import OpenNDSAuthenticatorService


@add_factory_to_mapper(CaptiveAuthenticatorServiceBase)
@lru_cache
def create_opennds_service() -> CaptiveAuthenticatorServiceBase:
    return OpenNDSAuthenticatorService()
