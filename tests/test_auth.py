def test_login_success(client):
    resp = client.post("/auth/login", json={"email": "admin@test.com", "password": "Admin123!"})
    assert resp.status_code == 200
    data = resp.json()
    assert "access_token" in data
    assert "refresh_token" in data
    assert data["user"]["rol"] == "Administrador"


def test_login_invalid(client):
    resp = client.post("/auth/login", json={"email": "admin@test.com", "password": "wrong"})
    assert resp.status_code == 401


def test_register_requires_admin(client, analista_token):
    resp = client.post(
        "/auth/register",
        json={"nombre": "Nuevo", "email": "nuevo@test.com", "password": "Pass1234!", "rol": "Analista"},
        headers={"Authorization": f"Bearer {analista_token}"},
    )
    assert resp.status_code == 403


def test_register_admin(client, admin_token):
    resp = client.post(
        "/auth/register",
        json={"nombre": "Nuevo", "email": "nuevo@test.com", "password": "Pass1234!", "rol": "Analista"},
        headers={"Authorization": f"Bearer {admin_token}"},
    )
    assert resp.status_code == 200
    assert resp.json()["email"] == "nuevo@test.com"


def test_refresh_token(client):
    login = client.post("/auth/login", json={"email": "admin@test.com", "password": "Admin123!"})
    refresh = login.json()["refresh_token"]
    resp = client.post("/auth/refresh", json={"refresh_token": refresh})
    assert resp.status_code == 200
    assert "access_token" in resp.json()


def test_logout(client, admin_token):
    login = client.post("/auth/login", json={"email": "admin@test.com", "password": "Admin123!"})
    refresh = login.json()["refresh_token"]
    resp = client.post(
        "/auth/logout",
        json={"refresh_token": refresh},
        headers={"Authorization": f"Bearer {admin_token}"},
    )
    assert resp.status_code == 200
