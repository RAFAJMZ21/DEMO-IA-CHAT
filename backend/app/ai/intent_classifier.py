from datetime import date, timedelta
from enum import Enum
import calendar
import re
from pathlib import Path

from app.ai.factory import get_ai_provider


class IntencionEnum(str, Enum):
    REPORTE_SEMANAL = "REPORTE_SEMANAL"
    REPORTE_MENSUAL = "REPORTE_MENSUAL"
    VENTAS_SUCURSAL = "VENTAS_SUCURSAL"
    METODOS_PAGO = "METODOS_PAGO"
    COMPARATIVO_PERIODOS = "COMPARATIVO_PERIODOS"
    KPI_GENERAL = "KPI_GENERAL"
    DESCONOCIDA = "DESCONOCIDA"


MESES = {
    "enero": 1, "febrero": 2, "marzo": 3, "abril": 4,
    "mayo": 5, "junio": 6, "julio": 7, "agosto": 8,
    "septiembre": 9, "octubre": 10, "noviembre": 11, "diciembre": 12,
}


class IntentClassifier:
    def __init__(self):
        self.provider = get_ai_provider()
        self.prompt = Path(__file__).parent.joinpath("prompts", "intent.txt").read_text()

    async def classify(self, mensaje: str) -> dict:
        try:
            result = await self.provider.complete_json(self.prompt, mensaje)
        except Exception:
            result = self._rule_based(mensaje)
        result = self._normalize(result, mensaje)
        return result

    def _rule_based(self, mensaje: str) -> dict:
        lower = mensaje.lower()
        if "reporte" in lower and "seman" in lower:
            return {"intencion": "REPORTE_SEMANAL", "fecha_inicio": None, "fecha_fin": None}
        if "reporte" in lower and "mens" in lower:
            return {"intencion": "REPORTE_MENSUAL", "fecha_inicio": None, "fecha_fin": None}
        if "sucursal" in lower:
            return {"intencion": "VENTAS_SUCURSAL", "fecha_inicio": None, "fecha_fin": None}
        if "pago" in lower or "método" in lower or "metodo" in lower:
            return {"intencion": "METODOS_PAGO", "fecha_inicio": None, "fecha_fin": None}
        if "compar" in lower or "anterior" in lower or "contra" in lower:
            return {"intencion": "COMPARATIVO_PERIODOS", "fecha_inicio": None, "fecha_fin": None}
        if any(w in lower for w in ["venta", "kpi", "resumen", "cómo van", "como van"]):
            return {"intencion": "KPI_GENERAL", "fecha_inicio": None, "fecha_fin": None}
        return {"intencion": "DESCONOCIDA", "fecha_inicio": None, "fecha_fin": None}

    def _normalize(self, result: dict, mensaje: str) -> dict:
        intencion = result.get("intencion", "DESCONOCIDA")
        inicio = result.get("fecha_inicio")
        fin = result.get("fecha_fin")
        if not inicio or not fin:
            parsed = self._extract_dates(mensaje)
            inicio = inicio or parsed[0]
            fin = fin or parsed[1]
        if not inicio or not fin:
            hoy = date.today()
            inicio_mes = hoy.replace(day=1)
            inicio, fin = inicio_mes.isoformat(), hoy.isoformat()
        return {
            "intencion": intencion,
            "fecha_inicio": inicio,
            "fecha_fin": fin,
        }

    def _extract_dates(self, mensaje: str) -> tuple[str | None, str | None]:
        lower = mensaje.lower()
        year = date.today().year

        # "1 al 7 de mayo"
        match = re.search(r"(\d{1,2})\s*al\s*(\d{1,2})\s+de\s+(\w+)", lower)
        if match:
            d1, d2, mes_name = int(match.group(1)), int(match.group(2)), match.group(3)
            mes = MESES.get(mes_name, date.today().month)
            return date(year, mes, d1).isoformat(), date(year, mes, d2).isoformat()

        # "mayo" alone -> full month
        for mes_name, mes_num in MESES.items():
            if mes_name in lower:
                last_day = calendar.monthrange(year, mes_num)[1]
                return date(year, mes_num, 1).isoformat(), date(year, mes_num, last_day).isoformat()

        return None, None
