from fastapi import APIRouter, Depends, Request
from slowapi import Limiter
from slowapi.util import get_remote_address
from sqlalchemy.orm import Session

from app.core.csrf import generate_csrf_token
from app.core.permissions import check_roles
from app.database import get_db
from app.dependencies import get_current_user
from app.models.usuario import Usuario
from app.schemas.auth import (
    LoginRequest,
    RecuperarRequest,
    RefreshRequest,
    RegisterRequest,
    ResetPasswordRequest,
    TokenResponse,
    UserResponse,
)
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Autenticación"])
limiter = Limiter(key_func=get_remote_address)


@router.post("/login", response_model=TokenResponse)
@limiter.limit("60/minute")
async def login(request: Request, data: LoginRequest, db: Session = Depends(get_db)):
    service = AuthService(db)
    ip = request.client.host if request.client else None
    return service.login(data.email, data.password, ip)


@router.post("/refresh", response_model=TokenResponse)
async def refresh(data: RefreshRequest, db: Session = Depends(get_db)):
    service = AuthService(db)
    return service.refresh(data.refresh_token)


@router.post("/logout")
async def logout(
    data: RefreshRequest,
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    service = AuthService(db)
    service.logout(data.refresh_token, current_user.id)
    return {"detail": "Sesión cerrada"}


@router.post("/register", response_model=UserResponse)
async def register(
    data: RegisterRequest,
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    check_roles(current_user, ["Administrador"])
    service = AuthService(db)
    user = service.register(data)
    return UserResponse(
        id=user.id,
        nombre=user.nombre,
        email=user.email,
        rol=user.rol.nombre,
        activo=user.activo,
    )


@router.post("/recuperar")
async def recuperar(data: RecuperarRequest, db: Session = Depends(get_db)):
    service = AuthService(db)
    token = service.solicitar_recuperacion(data.email)
    if token:
        print(f"[DEV] Token de recuperación para {data.email}: {token}")
    return {"detail": "Si el email existe, recibirá instrucciones de recuperación"}


@router.post("/reset")
async def reset_password(data: ResetPasswordRequest, db: Session = Depends(get_db)):
    service = AuthService(db)
    service.reset_password(data)
    return {"detail": "Contraseña actualizada correctamente"}


@router.get("/csrf")
async def get_csrf():
    token = generate_csrf_token()
    return {"csrf_token": token}
