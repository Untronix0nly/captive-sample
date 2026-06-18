from fastapi import Form
from pydantic import BaseModel


class CaptiveClientRequestParams(BaseModel):
    client_ip: str
    client_mac: str
    redir: str = "http://neverssl.com"

    @classmethod
    def from_form(
        cls,
        clientip: str = Form(...),
        clientmac: str = Form(...),
        redir: str = Form("http://neverssl.com"),
    ):
        return cls(client_ip=clientip, client_mac=clientmac, redir=redir)
