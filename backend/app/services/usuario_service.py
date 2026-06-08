from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.core.security import hash_password
from app.models.usuario import Usuario
from app.repositories.usuarios_repository import UsuariosRepository
from app.schemas.usuario import UsuarioCreate, UsuarioUpdate


class UsuarioService:
    def __init__(self, db: Session):
        self.repo = UsuariosRepository(db)

    def list_users(self) -> list[dict]:
        return [self._to_dict(u) for u in self.repo.list_all()]

    def create(self, data: UsuarioCreate) -> dict:
        if self.repo.get_by_email(data.email):
            raise HTTPException(status_code=400, detail="Email ya existe")
        rol = self.repo.get_rol_by_nombre(data.rol)
        if not rol:
            raise HTTPException(status_code=400, detail="Rol inválido")
        user = Usuario(
            nombre=data.nombre,
            email=data.email,
            password_hash=hash_password(data.password),
            rol_id=rol.id,
        )
        return self._to_dict(self.repo.create(user))

    def update(self, user_id: int, data: UsuarioUpdate) -> dict:
        user = self.repo.get_by_id(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        if data.nombre is not None:
            user.nombre = data.nombre
        if data.email is not None:
            user.email = data.email
        if data.password is not None:
            user.password_hash = hash_password(data.password)
        if data.rol is not None:
            rol = self.repo.get_rol_by_nombre(data.rol)
            if not rol:
                raise HTTPException(status_code=400, detail="Rol inválido")
            user.rol_id = rol.id
        if data.activo is not None:
            user.activo = data.activo
        return self._to_dict(self.repo.update(user))

    def delete(self, user_id: int) -> None:
        user = self.repo.get_by_id(user_id)
        if not user:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")
        self.repo.delete(user)

    @staticmethod
    def _to_dict(user: Usuario) -> dict:
        return {
            "id": user.id,
            "nombre": user.nombre,
            "email": user.email,
            "rol": user.rol.nombre,
            "activo": user.activo,
        }
