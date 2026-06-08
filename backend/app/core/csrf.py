import hashlib
import secrets

from fastapi import HTTPException, Request, status

from app.config import settings


def generate_csrf_token() -> str:
    return secrets.token_urlsafe(32)


def validate_csrf(request: Request, token: str | None) -> None:
    if request.method in ("GET", "HEAD", "OPTIONS"):
        return
    cookie_token = request.cookies.get("csrf_token")
    if not token or not cookie_token:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="CSRF token requerido")
    expected = hashlib.sha256(f"{cookie_token}{settings.csrf_secret}".encode()).hexdigest()
    if not secrets.compare_digest(token, expected):
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="CSRF token inválido")
