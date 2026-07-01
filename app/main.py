from fastapi import FastAPI

from app.core.lifespan import lifespan
from app.core.settings import settings

docs_enabled = settings.APP_ENV != "production"


app = FastAPI(
    title=settings.APP_NAME,
    description="Agentic Research Intelligence Assistant",
    version="0.1.0",
    lifespan=lifespan,
    docs_url="/docs" if docs_enabled else None,
    redoc_url="/redoc" if docs_enabled else None,
    openapi_url="/openapi.json" if docs_enabled else None,
)


@app.get("/")
async def root():
    return {"message": "Welcome to ARIA (Agentic Research Intelligence Assistant)"}
