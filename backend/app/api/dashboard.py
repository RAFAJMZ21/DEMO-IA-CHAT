from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models.usuario import Usuario
from app.schemas.dashboard import DashboardGraficasResponse, DashboardResumenResponse
from app.services.dashboard_service import DashboardService

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


@router.get("/resumen", response_model=DashboardResumenResponse)
async def resumen(
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    service = DashboardService(db)
    return service.get_resumen()


@router.get("/graficas", response_model=DashboardGraficasResponse)
async def graficas(
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    service = DashboardService(db)
    return service.get_graficas()
