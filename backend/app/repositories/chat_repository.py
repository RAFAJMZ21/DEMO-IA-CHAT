from app.models.historial_chat import HistorialChat
from app.repositories.base import BaseRepository


class ChatRepository(BaseRepository):
    def save_message(self, message: HistorialChat) -> HistorialChat:
        self.db.add(message)
        self.db.commit()
        self.db.refresh(message)
        return message

    def get_history(self, usuario_id: int, sesion_id: str | None = None, limit: int = 50) -> list[HistorialChat]:
        q = self.db.query(HistorialChat).filter(HistorialChat.usuario_id == usuario_id)
        if sesion_id:
            q = q.filter(HistorialChat.sesion_id == sesion_id)
        return q.order_by(HistorialChat.created_at.asc()).limit(limit).all()

    def get_sessions(self, usuario_id: int) -> list[str]:
        rows = (
            self.db.query(HistorialChat.sesion_id)
            .filter(HistorialChat.usuario_id == usuario_id)
            .distinct()
            .order_by(HistorialChat.created_at.desc())
            .limit(20)
            .all()
        )
        return [r[0] for r in rows]
