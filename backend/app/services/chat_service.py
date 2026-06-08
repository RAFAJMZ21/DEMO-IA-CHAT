import uuid
from datetime import date

from sqlalchemy.orm import Session

from app.ai.intent_classifier import IntencionEnum, IntentClassifier
from app.ai.response_builder import ResponseBuilder
from app.models.historial_chat import HistorialChat
from app.models.usuario import Usuario
from app.repositories.chat_repository import ChatRepository
from app.repositories.dashboard_repository import DashboardRepository
from app.repositories.ventas_repository import VentasRepository


class ChatService:
    def __init__(self, db: Session):
        self.db = db
        self.chat_repo = ChatRepository(db)
        self.ventas_repo = VentasRepository(db)
        self.dashboard_repo = DashboardRepository(db)
        self.classifier = IntentClassifier()
        self.response_builder = ResponseBuilder()

    async def send_message(
        self, usuario: Usuario, mensaje: str, sesion_id: str | None = None
    ) -> dict:
        sesion_id = sesion_id or str(uuid.uuid4())
        classification = await self.classifier.classify(mensaje)
        intencion = classification["intencion"]
        fecha_inicio = date.fromisoformat(classification["fecha_inicio"])
        fecha_fin = date.fromisoformat(classification["fecha_fin"])

        datos = await self._fetch_data(intencion, fecha_inicio, fecha_fin)

        if intencion == IntencionEnum.DESCONOCIDA.value:
            respuesta = self.response_builder.build_help()
        else:
            respuesta = await self.response_builder.build_analysis(intencion, datos, mensaje)

        msg_user = self.chat_repo.save_message(
            HistorialChat(
                usuario_id=usuario.id,
                sesion_id=sesion_id,
                rol_mensaje="usuario",
                contenido=mensaje,
                intencion=intencion,
            )
        )
        msg_asst = self.chat_repo.save_message(
            HistorialChat(
                usuario_id=usuario.id,
                sesion_id=sesion_id,
                rol_mensaje="asistente",
                contenido=respuesta,
                intencion=intencion,
                metadata_json={"datos": datos},
            )
        )

        return {
            "sesion_id": sesion_id,
            "respuesta": respuesta,
            "intencion": intencion,
            "datos": datos,
            "mensaje_usuario": self._to_dict(msg_user),
            "mensaje_asistente": self._to_dict(msg_asst),
        }

    async def _fetch_data(self, intencion: str, inicio: date, fin: date) -> dict | list | None:
        if intencion == IntencionEnum.VENTAS_SUCURSAL.value:
            return {"ventas_por_sucursal": self.ventas_repo.obtener_ventas_sucursal(inicio, fin)}
        if intencion == IntencionEnum.METODOS_PAGO.value:
            return {"metodos_pago": self.ventas_repo.obtener_metodos_pago(inicio, fin)}
        if intencion == IntencionEnum.COMPARATIVO_PERIODOS.value:
            inicio_ant, fin_ant = VentasRepository.mes_anterior(inicio, fin)
            return self.ventas_repo.obtener_comparativo_periodos(inicio, fin, inicio_ant, fin_ant)
        if intencion in (IntencionEnum.REPORTE_SEMANAL.value, IntencionEnum.REPORTE_MENSUAL.value):
            ventas = self.ventas_repo.obtener_ventas_periodo(inicio, fin)
            productos = self.ventas_repo.productos_mas_vendidos(inicio, fin)
            return {"ventas": ventas[:20], "productos_top": productos, "periodo": {"inicio": inicio.isoformat(), "fin": fin.isoformat()}}
        if intencion == IntencionEnum.KPI_GENERAL.value:
            return self.dashboard_repo.obtener_resumen_dashboard()
        return None

    def get_history(self, usuario_id: int, sesion_id: str | None = None) -> list[dict]:
        messages = self.chat_repo.get_history(usuario_id, sesion_id)
        return [self._to_dict(m) for m in messages]

    def get_sessions(self, usuario_id: int) -> list[str]:
        return self.chat_repo.get_sessions(usuario_id)

    @staticmethod
    def _to_dict(msg: HistorialChat) -> dict:
        return {
            "id": msg.id,
            "sesion_id": msg.sesion_id,
            "rol_mensaje": msg.rol_mensaje,
            "contenido": msg.contenido,
            "intencion": msg.intencion,
            "metadata_json": msg.metadata_json,
            "created_at": msg.created_at.isoformat() if msg.created_at else "",
        }
