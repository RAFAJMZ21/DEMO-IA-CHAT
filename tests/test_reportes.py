from unittest.mock import patch, MagicMock


def test_reporte_semanal_enqueue(client, admin_token):
    mock_task = MagicMock()
    mock_task.id = "task-123"
    with patch("app.services.reporte_service._get_pdf_task") as mock_get_task:
        mock_pdf = MagicMock()
        mock_pdf.delay.return_value = mock_task
        mock_get_task.return_value = mock_pdf
        resp = client.post(
            "/reportes/semanal",
            json={"fecha_inicio": "2026-05-01", "fecha_fin": "2026-05-07"},
            headers={"Authorization": f"Bearer {admin_token}"},
        )
    assert resp.status_code == 200
    data = resp.json()
    assert data["tipo"] == "semanal"
    assert data["estado"] in ("pendiente", "procesando")
