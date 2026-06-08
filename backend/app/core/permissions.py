from functools import wraps
from typing import Callable

from fastapi import Depends, HTTPException, status

from app.dependencies import get_current_user
from app.models.usuario import Usuario


def require_roles(allowed_roles: list[str]):
    def decorator(func: Callable):
        @wraps(func)
        async def wrapper(*args, current_user: Usuario = Depends(get_current_user), **kwargs):
            if current_user.rol.nombre not in allowed_roles:
                raise HTTPException(
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail="No tiene permisos para esta acción",
                )
            return await func(*args, current_user=current_user, **kwargs)

        return wrapper

    return decorator


def check_roles(user: Usuario, allowed_roles: list[str]) -> None:
    if user.rol.nombre not in allowed_roles:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No tiene permisos para esta acción",
        )
