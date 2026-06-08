"""Create initial admin user if not exists."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "backend"))

from app.core.security import hash_password
from app.database import SessionLocal
from app.models.usuario import Usuario
from app.repositories.usuarios_repository import UsuariosRepository


def main():
    db = SessionLocal()
    repo = UsuariosRepository(db)
    if repo.get_by_email("admin@empresa.com"):
        print("Admin ya existe.")
        return
    rol = repo.get_rol_by_nombre("Administrador")
    if not rol:
        print("Ejecute primero schema.sql y seed.sql")
        return
    user = Usuario(
        nombre="Admin Sistema",
        email="admin@empresa.com",
        password_hash=hash_password("Admin123!"),
        rol_id=rol.id,
    )
    repo.create(user)
    print("Admin creado: admin@empresa.com / Admin123!")


if __name__ == "__main__":
    main()
