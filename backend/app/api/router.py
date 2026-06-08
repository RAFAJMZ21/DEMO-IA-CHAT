from fastapi import APIRouter

from app.api import auth, chat, dashboard, reportes, sucursales, usuarios, ventas

api_router = APIRouter()
api_router.include_router(auth.router)
api_router.include_router(chat.router)
api_router.include_router(dashboard.router)
api_router.include_router(reportes.router)
api_router.include_router(sucursales.router)
api_router.include_router(ventas.router)
api_router.include_router(usuarios.router)
