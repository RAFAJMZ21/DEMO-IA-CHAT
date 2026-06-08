from unittest.mock import AsyncMock, patch


def test_chat_send(client, admin_token):
    mock_result = {
        "intencion": "KPI_GENERAL",
        "fecha_inicio": "2026-05-01",
        "fecha_fin": "2026-05-30",
    }
    with patch("app.services.chat_service.IntentClassifier") as MockClassifier:
        instance = MockClassifier.return_value
        instance.classify = AsyncMock(return_value=mock_result)
        with patch("app.services.chat_service.ResponseBuilder") as MockBuilder:
            builder = MockBuilder.return_value
            builder.build_analysis = AsyncMock(return_value="## Resumen\nVentas en análisis.")
            resp = client.post(
                "/chat/send",
                json={"mensaje": "¿Cómo van las ventas?"},
                headers={"Authorization": f"Bearer {admin_token}"},
            )
    assert resp.status_code == 200
    data = resp.json()
    assert "respuesta" in data
    assert data["intencion"] == "KPI_GENERAL"


def test_chat_history(client, admin_token):
    resp = client.get("/chat/history", headers={"Authorization": f"Bearer {admin_token}"})
    assert resp.status_code == 200
    assert "mensajes" in resp.json()
