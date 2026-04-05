from fastapi import APIRouter

from app.api.v1.businesses import router as businesses_router
from app.api.v1.enterprises import router as enterprises_router
from app.api.v1.menu_items import router as menu_items_router
from app.api.v1.owners import router as owners_router

api_router = APIRouter()
api_router.include_router(owners_router)
api_router.include_router(businesses_router)
api_router.include_router(enterprises_router)
api_router.include_router(menu_items_router)
