from datetime import datetime

from sqlalchemy import DateTime, Enum, ForeignKey, JSON, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class HistorialChat(Base):
    __tablename__ = "historial_chat"

    id: Mapped[int] = mapped_column(primary_key=True)
    usuario_id: Mapped[int] = mapped_column(ForeignKey("usuarios.id"))
    sesion_id: Mapped[str] = mapped_column(String(36), index=True)
    rol_mensaje: Mapped[str] = mapped_column(Enum("usuario", "asistente", name="rol_mensaje"))
    contenido: Mapped[str] = mapped_column(Text)
    intencion: Mapped[str | None] = mapped_column(String(50))
    metadata_json: Mapped[dict | None] = mapped_column(JSON)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    usuario: Mapped["Usuario"] = relationship(back_populates="historial_chat")


from app.models.usuario import Usuario  # noqa: E402
