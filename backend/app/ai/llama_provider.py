import httpx

from app.ai.provider import AIProvider
from app.config import settings


class LlamaProvider(AIProvider):
    def __init__(self):
        self.base_url = settings.ollama_base_url.rstrip("/")
        self.model = settings.ai_model

    async def complete(self, system: str, user: str) -> str:
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system},
                {"role": "user", "content": user},
            ],
            "stream": False,
        }
        async with httpx.AsyncClient(timeout=120.0) as client:
            try:
                resp = await client.post(f"{self.base_url}/api/chat", json=payload)
                resp.raise_for_status()
                data = resp.json()
                return data.get("message", {}).get("content", "")
            except (httpx.HTTPError, KeyError):
                return self._fallback(user)

    def _fallback(self, user: str) -> str:
        lower = user.lower()
        if "sucursal" in lower:
            return '{"intencion": "VENTAS_SUCURSAL", "fecha_inicio": null, "fecha_fin": null}'
        if "pago" in lower or "método" in lower or "metodo" in lower:
            return '{"intencion": "METODOS_PAGO", "fecha_inicio": null, "fecha_fin": null}'
        if "compar" in lower or "anterior" in lower:
            return '{"intencion": "COMPARATIVO_PERIODOS", "fecha_inicio": null, "fecha_fin": null}'
        if "reporte" in lower and "seman" in lower:
            return '{"intencion": "REPORTE_SEMANAL", "fecha_inicio": null, "fecha_fin": null}'
        if "reporte" in lower and "mens" in lower:
            return '{"intencion": "REPORTE_MENSUAL", "fecha_inicio": null, "fecha_fin": null}'
        if "venta" in lower or "kpi" in lower:
            return '{"intencion": "KPI_GENERAL", "fecha_inicio": null, "fecha_fin": null}'
        return '{"intencion": "DESCONOCIDA", "fecha_inicio": null, "fecha_fin": null}'
