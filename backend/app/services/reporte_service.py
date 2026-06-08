from datetime import date
from pathlib import Path

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.ai.response_builder import ResponseBuilder
from app.config import settings
from app.core.permissions import check_roles
from app.models.reporte_generado import ReporteGenerado
from app.models.usuario import Usuario
from app.repositories.auditoria_repository import AuditoriaRepository
from app.repositories.dashboard_repository import DashboardRepository
from app.repositories.reportes_repository import ReportesRepository
from app.repositories.ventas_repository import VentasRepository


def _get_pdf_task():
    from app.tasks.pdf_tasks import generate_pdf_task
    return generate_pdf_task


class ReporteService:
    def __init__(self, db: Session):
        self.db = db
        self.reportes_repo = ReportesRepository(db)
        self.ventas_repo = VentasRepository(db)
        self.dashboard_repo = DashboardRepository(db)
        self.audit = AuditoriaRepository(db)
        self.response_builder = ResponseBuilder()

    async def crear_reporte(
        self, usuario: Usuario, tipo: str, fecha_inicio: date, fecha_fin: date
    ) -> ReporteGenerado:
        check_roles(usuario, ["Administrador", "Analista", "Director"])

        ventas = self.ventas_repo.obtener_ventas_periodo(fecha_inicio, fecha_fin)
        productos = self.ventas_repo.productos_mas_vendidos(fecha_inicio, fecha_fin)
        sucursales = self.ventas_repo.obtener_ventas_sucursal(fecha_inicio, fecha_fin)
        metodos = self.ventas_repo.obtener_metodos_pago(fecha_inicio, fecha_fin)
        total = sum(v["total"] for v in ventas)
        kpis = {
            "total_ventas": total,
            "num_ventas": len(ventas),
            "ticket_promedio": total / len(ventas) if ventas else 0,
            "productos_top": productos[:5],
            "sucursales": sucursales,
            "metodos_pago": metodos,
        }

        reporte = ReporteGenerado(
            usuario_id=usuario.id,
            tipo=tipo,
            fecha_inicio=fecha_inicio,
            fecha_fin=fecha_fin,
            kpis_json=kpis,
            estado="pendiente",
        )
        reporte = self.reportes_repo.create(reporte)

        task = _get_pdf_task().delay(reporte.id)
        reporte.task_id = task.id
        reporte.estado = "procesando"
        reporte = self.reportes_repo.update(reporte)

        self.audit.log(
            "GENERAR_REPORTE",
            usuario_id=usuario.id,
            entidad="reportes_generados",
            entidad_id=reporte.id,
            detalle=f"{tipo} {fecha_inicio} - {fecha_fin}",
        )
        return reporte

    def get_reporte(self, reporte_id: int, usuario: Usuario) -> ReporteGenerado:
        reporte = self.reportes_repo.get_by_id(reporte_id)
        if not reporte:
            raise HTTPException(status_code=404, detail="Reporte no encontrado")
        if reporte.usuario_id != usuario.id and usuario.rol.nombre != "Administrador":
            raise HTTPException(status_code=403, detail="Sin acceso al reporte")
        return reporte

    def get_pdf_path(self, reporte_id: int, usuario: Usuario) -> Path:
        reporte = self.get_reporte(reporte_id, usuario)
        if reporte.estado != "completado" or not reporte.ruta_pdf:
            raise HTTPException(status_code=404, detail="PDF no disponible")
        path = Path(reporte.ruta_pdf)
        if not path.exists():
            raise HTTPException(status_code=404, detail="Archivo PDF no encontrado")
        return path

    def list_reportes(self, usuario: Usuario) -> list[ReporteGenerado]:
        return self.reportes_repo.list_by_user(usuario.id)
