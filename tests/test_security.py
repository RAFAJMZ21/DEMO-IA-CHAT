def test_rbac_usuarios_forbidden(client, analista_token):
    resp = client.get("/usuarios", headers={"Authorization": f"Bearer {analista_token}"})
    assert resp.status_code == 403


def test_rbac_usuarios_admin(client, admin_token):
    resp = client.get("/usuarios", headers={"Authorization": f"Bearer {admin_token}"})
    assert resp.status_code == 200


def test_unauthorized_access(client):
    resp = client.get("/ventas")
    assert resp.status_code == 401
