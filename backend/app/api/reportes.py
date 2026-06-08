from fastapi import APIRouter, Depends
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models.usuario import Usuario
from app.schemas.reporte import ReporteRequest, ReporteResponse
from app.services.reporte_service import ReporteService

router = APIRouter(prefix="/reportes", tags=["Reportes"])


@router.post("/semanal", response_model=ReporteResponse)
async def reporte_semanal(
    data: ReporteRequest,
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    service = ReporteService(db)
    reporte = await service.crear_reporte(
        current_user, "semanal", data.fecha_inicio, data.fecha_fin
    )
    return reporte


@router.post("/mensual", response_model=ReporteResponse)
async def reporte_mensual(
    data: ReporteRequest,
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    service = ReporteService(db)
    reporte = await service.crear_reporte(
        current_user, "mensual", data.fecha_inicio, data.fecha_fin
    )
    return reporte


@router.get("/pdf/{reporte_id}")
async def descargar_pdf(
    reporte_id: int,
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    service = ReporteService(db)
    path = service.get_pdf_path(reporte_id, current_user)
    return FileResponse(path, media_type="application/pdf", filename=path.name)


@router.get("/list")
async def list_reportes(
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    service = ReporteService(db)
    reportes = service.list_reportes(current_user)
    return [
        {
            "id": r.id,
            "tipo": r.tipo,
            "fecha_inicio": r.fecha_inicio,
            "fecha_fin": r.fecha_fin,
            "estado": r.estado,
            "task_id": r.task_id,
        }
        for r in reportes
    ]
