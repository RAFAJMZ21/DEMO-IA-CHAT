from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.permissions import check_roles
from app.database import get_db
from app.dependencies import get_current_user
from app.models.usuario import Usuario
from app.schemas.usuario import UsuarioCreate, UsuarioOut, UsuarioUpdate
from app.services.usuario_service import UsuarioService

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])


@router.get("", response_model=list[UsuarioOut])
async def list_usuarios(
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    check_roles(current_user, ["Administrador"])
    service = UsuarioService(db)
    return service.list_users()


@router.post("", response_model=UsuarioOut)
async def create_usuario(
    data: UsuarioCreate,
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    check_roles(current_user, ["Administrador"])
    service = UsuarioService(db)
    return service.create(data)


@router.put("/{user_id}", response_model=UsuarioOut)
async def update_usuario(
    user_id: int,
    data: UsuarioUpdate,
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    check_roles(current_user, ["Administrador"])
    service = UsuarioService(db)
    return service.update(user_id, data)


@router.delete("/{user_id}")
async def delete_usuario(
    user_id: int,
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    check_roles(current_user, ["Administrador"])
    service = UsuarioService(db)
    service.delete(user_id)
    return {"detail": "Usuario eliminado"}
