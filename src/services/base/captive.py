from abc import ABC, abstractmethod
from collections.abc import Generator

from src.models.client import Client


class CaptiveAuthenticatorServiceBase(ABC):
    @abstractmethod
    def authenticate(self, client_data: Client) -> None: ...

    @abstractmethod
    def disconnect(self, client_data: Client) -> None: ...

    @abstractmethod
    def get_clients(self) -> list[Client]: ...
