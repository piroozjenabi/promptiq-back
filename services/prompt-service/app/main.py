from fastapi import FastAPI

from app.api.v1.api import api_router
from app.core.config import settings
from app.admin import setup_admin

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Promptiq prompt-service API - share and render AI prompts in multiple languages",
    docs_url="/docs",         # Swagger UI
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    swagger_ui_parameters={
        "docExpansion": "none",
        "defaultModelsExpandDepth": -1,
    },
)

app.include_router(api_router, prefix="/api/v1")
setup_admin(app)

@app.get("/", tags=["Health"])
def root():
    return {
        "message": "Welcome to Promptiq",
        "docs": "/docs",
        "version": settings.app_version,
    }