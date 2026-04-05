from fastapi import APIRouter

from app.api.v1.prompts import router as prompts_router

api_router = APIRouter()
api_router.include_router(prompts_router)