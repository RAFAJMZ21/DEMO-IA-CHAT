from app.models.sucursal import Sucursal
from app.repositories.base import BaseRepository


class SucursalesRepository(BaseRepository):
    def listar_activas(self) -> list[dict]:
        rows = self.db.query(Sucursal).filter(Sucursal.activa.is_(True)).all()
        return [
            {
                "id": s.id,
                "nombre": s.nombre,
                "ciudad": s.ciudad,
                "direccion": s.direccion,
            }
            for s in rows
        ]
