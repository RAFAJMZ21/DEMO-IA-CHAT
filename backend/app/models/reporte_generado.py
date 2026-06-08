from datetime import date, datetime

from sqlalchemy import Date, DateTime, Enum, ForeignKey, JSON, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class ReporteGenerado(Base):
    __tablename__ = "reportes_generados"

    id: Mapped[int] = mapped_column(primary_key=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"))
    tipo: Mapped[str] = mapped_column(Enum("semanal", "mensual", name="tipo_reporte"))
    fecha_inicio: Mapped[date] = mapped_column(Date)
    fecha_fin: Mapped[date] = mapped_column(Date)
    ruta_pdf: Mapped[str | None] = mapped_column(String(500))
    kpis_json: Mapped[dict | None] = mapped_column(JSON)
    conclusiones: Mapped[str | None] = mapped_column(Text)
    estado: Mapped[str] = mapped_column(
        Enum("pendiente", "procesando", "completado", "error", name="estado_reporte"),
        default="pendiente",
    )
    task_id: Mapped[str | None] = mapped_column(String(100))
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    usuario: Mapped["Usuario"] = relationship(back_populates="reportes")


from app.models.usuario import Usuario  # noqa: E402
