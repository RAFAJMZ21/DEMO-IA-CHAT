from pathlib import Path

from app.ai.factory import get_ai_provider


class ResponseBuilder:
    def __init__(self):
        self.provider = get_ai_provider()
        self.analysis_prompt = Path(__file__).parent.joinpath("prompts", "analysis.txt").read_text()

    async def build_analysis(self, intencion: str, datos: dict, mensaje: str) -> str:
        try:
            user_content = f"Intención: {intencion}\nPregunta: {mensaje}\nDatos: {datos}"
            return await self.provider.complete(self.analysis_prompt, user_content)
        except Exception:
            return self._fallback(intencion, datos)

    def _fallback(self, intencion: str, datos: dict) -> str:
        lines = [f"## Análisis: {intencion.replace('_', ' ').title()}", ""]
        if isinstance(datos, dict):
            for key, value in datos.items():
                if isinstance(value, list) and value:
                    lines.append(f"**{key.replace('_', ' ').title()}:**")
                    for item in value[:5]:
                        if isinstance(item, dict):
                            lines.append(f"- {item}")
                        else:
                            lines.append(f"- {item}")
                    lines.append("")
                elif not isinstance(value, (list, dict)):
                    lines.append(f"- **{key}:** {value}")
        return "\n".join(lines)

    def build_help(self) -> str:
        return """## ¿En qué puedo ayudarte?

Puedo consultar datos reales de ventas y generar análisis. Ejemplos:

- *Genera el reporte semanal del 1 al 7 de mayo*
- *Muéstrame las ventas por sucursal*
- *¿Cuál fue el método de pago más utilizado?*
- *Compara las ventas de este mes contra el anterior*
- *¿Cómo van las ventas?*
"""
