

from fastapi import APIRouter, Depends, Request, Form
from fastapi.responses import HTMLResponse
from pydantic_extra_types.phone_numbers import PhoneNumber

from src.api.v1.params import CaptiveClientRequestParams
from src.models.client import Client
from src.services.base.authenticator import PhoneCodeAuthenticatorBase
from src.services.base.captive import CaptiveAuthenticatorServiceBase
from src.templates import templates

router = APIRouter()


@router.get("/login", response_class=HTMLResponse)
def login_page(
    request: Request,
    client: CaptiveClientRequestParams = Depends(CaptiveClientRequestParams.from_form),
):
    return templates.TemplateResponse(
        "login.html",
        {
            "request": request,
            "client_ip": client.client_ip,
            "client_mac": client.client_mac,
            "redir": client.redir,
        },
    )


@router.post("/send-code", response_class=HTMLResponse)
def send_code_page(
        request: Request,
        phone: str = Form(...),
        client: CaptiveClientRequestParams = Depends(CaptiveClientRequestParams.from_form),
        code_authenticator: PhoneCodeAuthenticatorBase = Depends(),
):
    code_authenticator.send_code(phone=phone)
    
    return templates.TemplateResponse(
        "verify.html",
        {
            "request": request,
            "phone": phone,
            "client_ip": client.client_ip,
            "client_mac": client.client_mac,
            "redir": client.redir,
        }
    )
    
    
@router.post("/verify-code", response_class=HTMLResponse)
def verify_code_page(
        request: Request,
        phone: str = Form(...),
        code: str = Form(...),
        client: CaptiveClientRequestParams = Depends(CaptiveClientRequestParams.from_form),
        code_authenticator: PhoneCodeAuthenticatorBase = Depends(),
        captive_portal: CaptiveAuthenticatorServiceBase = Depends()
):
    if not code_authenticator.verify_code(phone=PhoneNumber(phone), code=code):
        return templates.TemplateResponse(
            "error.html",
            {
                "request": request,
                "message": "Неверный или просроченный код",
            }
        )
    captive_portal.authenticate(
        client_data=Client(
            client_ip=client.client_ip,
            client_mac=client.client_mac,
            token=None
        )
    )
    return templates.TemplateResponse(
        "success.html",
        {
            "request": request,
            "redir": client.redir,
        }
    )