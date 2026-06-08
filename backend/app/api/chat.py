from fastapi import APIRouter, Depends, Query, Request
from slowapi import Limiter
from slowapi.util import get_remote_address
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies import get_current_user
from app.models.usuario import Usuario
from app.schemas.chat import ChatSendRequest, ChatSendResponse
from app.services.chat_service import ChatService

router = APIRouter(prefix="/chat", tags=["Chat IA"])
limiter = Limiter(key_func=get_remote_address)


@router.post("/send", response_model=ChatSendResponse)
@limiter.limit("30/minute")
async def send_message(
    request: Request,
    data: ChatSendRequest,
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    service = ChatService(db)
    result = await service.send_message(current_user, data.mensaje, data.sesion_id)
    return result


@router.get("/history")
async def get_history(
    sesion_id: str | None = Query(None),
    current_user: Usuario = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    service = ChatService(db)
    return {
        "mensajes": service.get_history(current_user.id, sesion_id),
        "sesiones": service.get_sessions(current_user.id),
    }
