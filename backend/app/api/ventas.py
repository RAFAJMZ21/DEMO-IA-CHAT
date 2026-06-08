from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.core.permissions import check_roles
from app.database import get_db
from app.dependencies import get_current_user
from app.models.usuario import Usuario
from app.repositories.ventas_repository import VentasRepository
from app.schemas.venta import VentasListResponse

router = APIRouter(prefix="/ventas", tags=["Ventas"])


@router.get("", response_model=VentasListResponse)
async def list_ventas(
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=100),
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    check_roles(current_user, ["Administrador", "Analista", "Director"])
    repo = VentasRepository(db)
    items, total = repo.listar_ventas(skip, limit)
    return VentasListResponse(items=items, total=total, skip=skip, limit=limit)
