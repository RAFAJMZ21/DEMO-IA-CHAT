from sqlalchemy.orm import joinedload

from app.models.rol import Rol
from app.models.usuario import PasswordResetToken, RefreshToken, Usuario
from app.repositories.base import BaseRepository


class UsuariosRepository(BaseRepository):
    def get_by_email(self, email: str) -> Usuario | None:
        return (
            self.db.query(Usuario)
            .options(joinedload(Usuario.rol))
            .filter(Usuario.email == email)
            .first()
        )

    def get_by_id(self, user_id: int) -> Usuario | None:
        return (
            self.db.query(Usuario)
            .options(joinedload(Usuario.rol))
            .filter(Usuario.id == user_id)
            .first()
        )

    def list_all(self) -> list[Usuario]:
        return self.db.query(Usuario).options(joinedload(Usuario.rol)).all()

    def create(self, usuario: Usuario) -> Usuario:
        self.db.add(usuario)
        self.db.commit()
        self.db.refresh(usuario)
        return usuario

    def update(self, usuario: Usuario) -> Usuario:
        self.db.commit()
        self.db.refresh(usuario)
        return usuario

    def delete(self, usuario: Usuario) -> None:
        self.db.delete(usuario)
        self.db.commit()

    def get_rol_by_nombre(self, nombre: str) -> Rol | None:
        return self.db.query(Rol).filter(Rol.nombre == nombre).first()

    def save_refresh_token(self, token: RefreshToken) -> RefreshToken:
        self.db.add(token)
        self.db.commit()
        return token

    def get_refresh_token(self, token_hash: str) -> RefreshToken | None:
        return (
            self.db.query(RefreshToken)
            .filter(RefreshToken.token_hash == token_hash, RefreshToken.revoked.is_(False))
            .first()
        )

    def revoke_refresh_token(self, token: RefreshToken) -> None:
        token.revoked = True
        self.db.commit()

    def save_reset_token(self, token: PasswordResetToken) -> PasswordResetToken:
        self.db.add(token)
        self.db.commit()
        return token

    def get_reset_token(self, token_hash: str) -> PasswordResetToken | None:
        return (
            self.db.query(PasswordResetToken)
            .filter(
                PasswordResetToken.token_hash == token_hash,
                PasswordResetToken.used.is_(False),
            )
            .first()
        )
