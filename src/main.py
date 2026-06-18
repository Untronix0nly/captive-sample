import uvicorn
from fastapi import FastAPI, APIRouter

from src.api.v1 import captive
from src.dependencies.main import setup_dependencies

app = FastAPI(
    openapi_url="/api/captive/openapi.json",
    title="Captive API",
    docs_url="/api/captive/openapi",
)


app.include_router(captive.router, prefix="/captive", tags=["captive"])


setup_dependencies(app)


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)


