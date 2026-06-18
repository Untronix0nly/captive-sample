import json
import subprocess

from src.exceptions.captive import CaptiveServiceError
from src.models.client import Client
from src.services.base.captive import CaptiveAuthenticatorServiceBase


class OpenNDSAuthenticatorService(CaptiveAuthenticatorServiceBase):
    def authenticate(self, client_data: Client) -> None:
        self._run_ndsctl("auth", str(client_data.client_mac))

    def disconnect(self, client_data: Client) -> None:
        self._run_ndsctl("deauth", str(client_data.client_mac))

    def get_clients(self) -> list[Client]:
        users_json = json.loads(self._run_ndsctl("users"))
        return [
            Client(
                client_ip=client["ip"],
                client_mac=client["mac"],
            )
            for client in users_json["clients"].values()
        ]

    def _run_ndsctl(self, *args: str) -> str:
        try:
            result = subprocess.run(
                ["ndsctl", *args],
                capture_output=True,
                check=True,
                text=True,
                timeout=5,
            )
            return result.stdout
        except subprocess.CalledProcessError as exc:
            raise CaptiveServiceError(
                "Could not authenticate client with OpenNDS: "
                f"{exc.stderr or exc.stdout or exc}"
            ) from exc
        except subprocess.TimeoutExpired as exc:
            raise CaptiveServiceError(
                "OpenNDS authentication timeout for client"
            ) from exc
