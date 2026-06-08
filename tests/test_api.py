def test_health(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"


def test_dashboard_requires_auth(client):
    resp = client.get("/dashboard/resumen")
    assert resp.status_code == 401


def test_dashboard_resumen(client, admin_token):
    resp = client.get("/dashboard/resumen", headers={"Authorization": f"Bearer {admin_token}"})
    assert resp.status_code == 200
    data = resp.json()
    assert "ventas_totales" in data
    assert "num_sucursales" in data


def test_sucursales(client, admin_token):
    resp = client.get("/sucursales", headers={"Authorization": f"Bearer {admin_token}"})
    assert resp.status_code == 200
    assert isinstance(resp.json(), list)
