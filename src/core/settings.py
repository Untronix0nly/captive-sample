from pydantic import Field
from pydantic_settings import BaseSettings


class ApplicationSettings(BaseSettings):
    ttl_seconds: int = Field(
        360, description="Время жизни кода доступа", alias="TTL_SECONDS"
    )


settings = ApplicationSettings()
