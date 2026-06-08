from datetime import datetime
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, select_autoescape
from weasyprint import HTML

from app.config import settings
from app.pdf.charts import chart_bars, chart_pie


class PDFGenerator:
    def __init__(self):
        templates_dir = Path(__file__).parent / "templates"
        self.env = Environment(
            loader=FileSystemLoader(str(templates_dir)),
            autoescape=select_autoescape(["html"]),
        )
        self.storage = Path(settings.reportes_storage_path)
        self.storage.mkdir(parents=True, exist_ok=True)

    def generate(
        self,
        reporte_id: int,
        tipo: str,
        fecha_inicio: str,
        fecha_fin: str,
        kpis: dict,
        conclusiones: str = "",
    ) -> str:
        template_name = "reporte_semanal.html" if tipo == "semanal" else "reporte_mensual.html"
        template = self.env.get_template(template_name)

        chart_sucursales = ""
        if kpis.get("sucursales"):
            labels = [s["sucursal"] for s in kpis["sucursales"]]
            values = [s["total_ventas"] for s in kpis["sucursales"]]
            if labels and any(values):
                chart_sucursales = chart_bars(labels, values, "Ventas por Sucursal")

        chart_metodos = ""
        if kpis.get("metodos_pago"):
            labels = [m["metodo_pago"] for m in kpis["metodos_pago"]]
            values = [m["total"] for m in kpis["metodos_pago"]]
            if labels and any(values):
                chart_metodos = chart_pie(labels, values, "Métodos de Pago")

        html = template.render(
            tipo=tipo,
            fecha_inicio=fecha_inicio,
            fecha_fin=fecha_fin,
            kpis=kpis,
            chart_sucursales=chart_sucursales,
            chart_metodos=chart_metodos,
            conclusiones=conclusiones.replace("\n", "<br>"),
            fecha_generacion=datetime.now().strftime("%Y-%m-%d %H:%M"),
        )

        filename = f"reporte_{tipo}_{reporte_id}_{datetime.now().strftime('%Y%m%d%H%M%S')}.pdf"
        output_path = self.storage / filename
        HTML(string=html).write_pdf(str(output_path))
        return str(output_path)
