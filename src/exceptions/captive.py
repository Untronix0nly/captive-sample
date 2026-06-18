from http import HTTPStatus

from fastapi import HTTPException


class CaptiveServiceError(HTTPException):
    def __init__(self, message: str, code: int = HTTPStatus.BAD_REQUEST) -> None:
        super().__init__(status_code=code, detail=message)
