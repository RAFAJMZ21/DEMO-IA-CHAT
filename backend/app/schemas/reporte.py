from datetime import date

from pydantic import BaseModel, Field


class ReporteRequest(BaseModel):
    fecha_inicio: date
    fecha_fin: date


class ReporteResponse(BaseModel):
    id: int
    tipo: str
    fecha_inicio: date
    fecha_fin: date
    estado: str
    task_id: str | None = None
    ruta_pdf: str | None = None
    conclusiones: str | None = None

    class Config:
        from_attributes = True
