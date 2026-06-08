from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models.usuario import Usuario
from app.repositories.sucursales_repository import SucursalesRepository

router = APIRouter(prefix="/sucursales", tags=["Sucursales"])


@router.get("")
async def list_sucursales(
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    repo = SucursalesRepository(db)
    return repo.listar_activas()
