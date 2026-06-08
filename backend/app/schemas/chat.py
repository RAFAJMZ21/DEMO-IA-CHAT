from pydantic import BaseModel, Field


class ChatSendRequest(BaseModel):
    mensaje: str = Field(min_length=1, max_length=2000)
    sesion_id: str | None = None


class ChatMessageResponse(BaseModel):
    id: int
    sesion_id: str
    rol_mensaje: str
    contenido: str
    intencion: str | None = None
    metadata_json: dict | None = None
    created_at: str


class ChatSendResponse(BaseModel):
    sesion_id: str
    respuesta: str
    intencion: str
    datos: dict | None = None
    mensaje_usuario: ChatMessageResponse
    mensaje_asistente: ChatMessageResponse
