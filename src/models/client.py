from pydantic import BaseModel
from pydantic import IPvAnyAddress
from pydantic_extra_types.mac_address import MacAddress


class Client(BaseModel):
    client_ip: IPvAnyAddress
    client_mac: MacAddress
    token: str | None = None
