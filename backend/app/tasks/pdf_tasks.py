import asyncio

from app.database import SessionLocal
from app.models.reporte_generado import ReporteGenerado
from app.ai.response_builder import ResponseBuilder
from app.tasks.celery_app import celery_app


@celery_app.task(bind=True, name="generate_pdf")
def generate_pdf_task(self, reporte_id: int) -> dict:
    db = SessionLocal()
    try:
        reporte = db.query(ReporteGenerado).filter(ReporteGenerado.id == reporte_id).first()
        if not reporte:
            return {"error": "Reporte no encontrado"}

        reporte.estado = "procesando"
        db.commit()

        kpis = reporte.kpis_json or {}
        builder = ResponseBuilder()
        try:
            conclusiones = asyncio.run(
                builder.build_analysis(
                    f"REPORTE_{reporte.tipo.upper()}",
                    kpis,
                    f"Genera conclusiones ejecutivas para reporte {reporte.tipo}",
                )
            )
        except Exception:
            conclusiones = "Reporte generado con datos del periodo seleccionado."

        from app.pdf.generator import PDFGenerator

        generator = PDFGenerator()
        path = generator.generate(
            reporte_id=reporte.id,
            tipo=reporte.tipo,
            fecha_inicio=str(reporte.fecha_inicio),
            fecha_fin=str(reporte.fecha_fin),
            kpis=kpis,
            conclusiones=conclusiones,
        )

        reporte.ruta_pdf = path
        reporte.conclusiones = conclusiones
        reporte.estado = "completado"
        db.commit()
        return {"reporte_id": reporte_id, "path": path, "estado": "completado"}
    except Exception as e:
        reporte = db.query(ReporteGenerado).filter(ReporteGenerado.id == reporte_id).first()
        if reporte:
            reporte.estado = "error"
            db.commit()
        return {"error": str(e)}
    finally:
        db.close()
