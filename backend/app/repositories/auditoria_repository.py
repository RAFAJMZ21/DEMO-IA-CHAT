from app.models.auditoria import Auditoria
from app.repositories.base import BaseRepository


class AuditoriaRepository(BaseRepository):
    def log(
        self,
        accion: str,
        usuario_id: int | None = None,
        entidad: str | None = None,
        entidad_id: int | None = None,
        detalle: str | None = None,
        ip_address: str | None = None,
    ) -> Auditoria:
        entry = Auditoria(
            usuario_id=usuario_id,
            accion=accion,
            entidad=entidad,
            entidad_id=entidad_id,
            detalle=detalle,
            ip_address=ip_address,
        )
        self.db.add(entry)
        self.db.commit()
        return entry
