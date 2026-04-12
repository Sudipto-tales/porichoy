from fastapi import APIRouter

from app.api.v1 import auth, api_keys, templates, designs

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(auth.router)
api_router.include_router(api_keys.router)
api_router.include_router(templates.router)
api_router.include_router(designs.router)
