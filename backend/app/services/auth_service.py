from datetime import datetime, timezone

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.security import (
    create_access_token,
    create_refresh_token,
    create_reset_token,
    decode_token,
    hash_password,
    hash_token,
    verify_password,
)
from app.models.usuario import PasswordResetToken, RefreshToken, Usuario
from app.repositories.auditoria_repository import AuditoriaRepository
from app.repositories.usuarios_repository import UsuariosRepository
from app.schemas.auth import RegisterRequest, ResetPasswordRequest, TokenResponse, UserResponse


class AuthService:
    def __init__(self, db: Session):
        self.db = db
        self.users = UsuariosRepository(db)
        self.audit = AuditoriaRepository(db)

    def login(self, email: str, password: str, ip: str | None = None) -> TokenResponse:
        user = self.users.get_by_email(email)
        if not user or not verify_password(password, user.password_hash):
            raise HTTPException(status_code=401, detail="Credenciales inválidas")
        if not user.activo:
            raise HTTPException(status_code=403, detail="Usuario inactivo")

        access = create_access_token(str(user.id), {"rol": user.rol.nombre})
        refresh, token_hash, expires = create_refresh_token(str(user.id))
        self.users.save_refresh_token(
            RefreshToken(usuario_id=user.id, token_hash=token_hash, expires_at=expires)
        )
        self.audit.log("LOGIN", usuario_id=user.id, ip_address=ip)
        return TokenResponse(
            access_token=access,
            refresh_token=refresh,
            user=UserResponse(
                id=user.id,
                nombre=user.nombre,
                email=user.email,
                rol=user.rol.nombre,
                activo=user.activo,
            ),
        )

    def refresh(self, refresh_token: str) -> TokenResponse:
        payload = decode_token(refresh_token)
        if payload.get("type") != "refresh":
            raise HTTPException(status_code=401, detail="Token inválido")
        token_hash = payload.get("jti")
        stored = self.users.get_refresh_token(token_hash)
        if not stored:
            raise HTTPException(status_code=401, detail="Token expirado o revocado")
        expires = stored.expires_at
        if expires.tzinfo is None:
            expires = expires.replace(tzinfo=timezone.utc)
        if expires < datetime.now(timezone.utc):
            raise HTTPException(status_code=401, detail="Token expirado o revocado")
        user = self.users.get_by_id(int(payload["sub"]))
        if not user or not user.activo:
            raise HTTPException(status_code=401, detail="Usuario no válido")
        access = create_access_token(str(user.id), {"rol": user.rol.nombre})
        return TokenResponse(access_token=access, refresh_token=refresh_token)

    def logout(self, refresh_token: str, user_id: int) -> None:
        try:
            payload = decode_token(refresh_token)
            token_hash = payload.get("jti")
            stored = self.users.get_refresh_token(token_hash)
            if stored:
                self.users.revoke_refresh_token(stored)
        except ValueError:
            pass
        self.audit.log("LOGOUT", usuario_id=user_id)

    def register(self, data: RegisterRequest) -> Usuario:
        if self.users.get_by_email(data.email):
            raise HTTPException(status_code=400, detail="Email ya registrado")
        rol = self.users.get_rol_by_nombre(data.rol)
        if not rol:
            raise HTTPException(status_code=400, detail="Rol inválido")
        user = Usuario(
            nombre=data.nombre,
            email=data.email,
            password_hash=hash_password(data.password),
            rol_id=rol.id,
        )
        return self.users.create(user)

    def solicitar_recuperacion(self, email: str) -> str | None:
        user = self.users.get_by_email(email)
        if not user:
            return None
        raw, token_hash, expires = create_reset_token()
        self.users.save_reset_token(
            PasswordResetToken(usuario_id=user.id, token_hash=token_hash, expires_at=expires)
        )
        return raw

    def reset_password(self, data: ResetPasswordRequest) -> None:
        token_hash = hash_token(data.token)
        stored = self.users.get_reset_token(token_hash)
        if not stored or stored.expires_at < datetime.now(timezone.utc):
            raise HTTPException(status_code=400, detail="Token inválido o expirado")
        user = self.users.get_by_id(stored.usuario_id)
        if not user:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        user.password_hash = hash_password(data.new_password)
        stored.used = True
        self.users.update(user)
        self.audit.log("RESET_PASSWORD", usuario_id=user.id)
