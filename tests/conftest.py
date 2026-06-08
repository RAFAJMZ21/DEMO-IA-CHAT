import os
import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "backend"))

os.environ.setdefault("JWT_SECRET", "test-secret-key-for-pytest")
os.environ.setdefault("DATABASE_URL", "sqlite://")
os.environ.setdefault("REDIS_URL", "redis://localhost:6379/0")
os.environ.setdefault("AI_PROVIDER", "ollama")

from app.database import get_db
from app.main import app
from app.models.base import Base
from app.models.rol import Rol
from app.models.usuario import Usuario
from app.core.security import hash_password

engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    db.add_all([
        Rol(id=1, nombre="Administrador", descripcion="Admin"),
        Rol(id=2, nombre="Analista", descripcion="Analista"),
        Rol(id=3, nombre="Director", descripcion="Director"),
    ])
    db.add(Usuario(
        id=1, rol_id=1, nombre="Admin", email="admin@test.com",
        password_hash=hash_password("Admin123!"), activo=True,
    ))
    db.add(Usuario(
        id=2, rol_id=2, nombre="Analista", email="analista@test.com",
        password_hash=hash_password("Analista123!"), activo=True,
    ))
    db.commit()
    db.close()
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def db():
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()


@pytest.fixture
def client(db):
    def override_get_db():
        try:
            yield db
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


@pytest.fixture
def admin_token(client):
    resp = client.post("/auth/login", json={"email": "admin@test.com", "password": "Admin123!"})
    assert resp.status_code == 200
    return resp.json()["access_token"]


@pytest.fixture
def analista_token(client):
    resp = client.post("/auth/login", json={"email": "analista@test.com", "password": "Analista123!"})
    assert resp.status_code == 200
    return resp.json()["access_token"]
