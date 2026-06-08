from app.models.reporte_generado import ReporteGenerado
from app.repositories.base import BaseRepository


class ReportesRepository(BaseRepository):
    def create(self, reporte: ReporteGenerado) -> ReporteGenerado:
        self.db.add(reporte)
        self.db.commit()
        self.db.refresh(reporte)
        return reporte

    def get_by_id(self, reporte_id: int) -> ReporteGenerado | None:
        return self.db.query(ReporteGenerado).filter(ReporteGenerado.id == reporte_id).first()

    def update(self, reporte: ReporteGenerado) -> ReporteGenerado:
        self.db.commit()
        self.db.refresh(reporte)
        return reporte

    def list_by_user(self, usuario_id: int, limit: int = 20) -> list[ReporteGenerado]:
        return (
            self.db.query(ReporteGenerado)
            .filter(ReporteGenerado.usuario_id == usuario_id)
            .order_by(ReporteGenerado.created_at.desc())
            .limit(limit)
            .all()
        )
