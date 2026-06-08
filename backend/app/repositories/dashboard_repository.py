from datetime import date, datetime

from sqlalchemy import func

from app.models.detalle_venta import DetalleVenta
from app.models.producto import Producto
from app.models.sucursal import Sucursal
from app.models.venta import Venta
from app.repositories.base import BaseRepository
from app.repositories.ventas_repository import VentasRepository


class DashboardRepository(BaseRepository):
    def obtener_resumen_dashboard(self) -> dict:
        hoy = date.today()
        inicio_mes = hoy.replace(day=1)
        inicio_dt = datetime.combine(inicio_mes, datetime.min.time())
        fin_dt = datetime.combine(hoy, datetime.max.time())

        ventas_totales = float(
            self.db.query(func.coalesce(func.sum(Venta.total), 0)).scalar() or 0
        )
        ventas_mes = float(
            self.db.query(func.coalesce(func.sum(Venta.total), 0))
            .filter(Venta.fecha >= inicio_dt, Venta.fecha <= fin_dt)
            .scalar()
            or 0
        )
        num_ventas_mes = int(
            self.db.query(func.count(Venta.id))
            .filter(Venta.fecha >= inicio_dt, Venta.fecha <= fin_dt)
            .scalar()
            or 0
        )
        ticket_promedio = ventas_mes / num_ventas_mes if num_ventas_mes > 0 else 0
        num_sucursales = int(
            self.db.query(func.count(Sucursal.id)).filter(Sucursal.activa.is_(True)).scalar() or 0
        )

        ventas_repo = VentasRepository(self.db)
        productos_top = ventas_repo.productos_mas_vendidos(inicio_mes, hoy, limit=5)

        return {
            "ventas_totales": ventas_totales,
            "ventas_mes": ventas_mes,
            "ticket_promedio": round(ticket_promedio, 2),
            "num_sucursales": num_sucursales,
            "productos_mas_vendidos": productos_top,
        }

    def obtener_graficas(self) -> dict:
        hoy = date.today()
        inicio_mes = hoy.replace(day=1)
        inicio_dt = datetime.combine(inicio_mes, datetime.min.time())
        fin_dt = datetime.combine(hoy, datetime.max.time())

        ventas_repo = VentasRepository(self.db)
        por_sucursal = ventas_repo.obtener_ventas_sucursal(inicio_mes, hoy)
        por_metodo = ventas_repo.obtener_metodos_pago(inicio_mes, hoy)

        # Ventas diarias del mes
        rows = (
            self.db.query(
                func.date(Venta.fecha).label("dia"),
                func.coalesce(func.sum(Venta.total), 0).label("total"),
            )
            .filter(Venta.fecha >= inicio_dt, Venta.fecha <= fin_dt)
            .group_by(func.date(Venta.fecha))
            .order_by(func.date(Venta.fecha))
            .all()
        )
        ventas_diarias = [
            {"fecha": str(r.dia), "total": float(r.total)} for r in rows
        ]

        return {
            "ventas_por_sucursal": por_sucursal,
            "ventas_por_metodo_pago": por_metodo,
            "ventas_diarias": ventas_diarias,
        }
