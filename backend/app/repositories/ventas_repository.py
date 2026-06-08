from datetime import date, datetime, timedelta
from decimal import Decimal

from sqlalchemy import func
from sqlalchemy.orm import joinedload

from app.models.detalle_venta import DetalleVenta
from app.models.producto import Producto
from app.models.sucursal import Sucursal
from app.models.venta import Venta
from app.repositories.base import BaseRepository


class VentasRepository(BaseRepository):
    def obtener_ventas_periodo(
        self, fecha_inicio: date, fecha_fin: date
    ) -> list[dict]:
        inicio = datetime.combine(fecha_inicio, datetime.min.time())
        fin = datetime.combine(fecha_fin, datetime.max.time())
        rows = (
            self.db.query(Venta)
            .options(joinedload(Venta.sucursal), joinedload(Venta.metodo_pago))
            .filter(Venta.fecha >= inicio, Venta.fecha <= fin)
            .order_by(Venta.fecha.desc())
            .all()
        )
        return [
            {
                "id": v.id,
                "fecha": v.fecha.isoformat(),
                "total": float(v.total),
                "sucursal": v.sucursal.nombre,
                "metodo_pago": v.metodo_pago.nombre,
            }
            for v in rows
        ]

    def obtener_ventas_sucursal(
        self, fecha_inicio: date, fecha_fin: date
    ) -> list[dict]:
        inicio = datetime.combine(fecha_inicio, datetime.min.time())
        fin = datetime.combine(fecha_fin, datetime.max.time())
        rows = (
            self.db.query(
                Sucursal.nombre,
                Sucursal.ciudad,
                func.count(Venta.id).label("num_ventas"),
                func.coalesce(func.sum(Venta.total), 0).label("total_ventas"),
            )
            .outerjoin(
                Venta,
                (Venta.sucursal_id == Sucursal.id)
                & (Venta.fecha >= inicio)
                & (Venta.fecha <= fin),
            )
            .group_by(Sucursal.id, Sucursal.nombre, Sucursal.ciudad)
            .all()
        )
        return [
            {
                "sucursal": r.nombre,
                "ciudad": r.ciudad,
                "num_ventas": int(r.num_ventas or 0),
                "total_ventas": float(r.total_ventas or 0),
            }
            for r in rows
        ]

    def obtener_metodos_pago(
        self, fecha_inicio: date, fecha_fin: date
    ) -> list[dict]:
        from app.models.metodo_pago import MetodoPago

        inicio = datetime.combine(fecha_inicio, datetime.min.time())
        fin = datetime.combine(fecha_fin, datetime.max.time())
        rows = (
            self.db.query(
                MetodoPago.nombre,
                func.count(Venta.id).label("num_ventas"),
                func.coalesce(func.sum(Venta.total), 0).label("total"),
            )
            .outerjoin(
                Venta,
                (Venta.metodo_pago_id == MetodoPago.id)
                & (Venta.fecha >= inicio)
                & (Venta.fecha <= fin),
            )
            .group_by(MetodoPago.id, MetodoPago.nombre)
            .order_by(func.coalesce(func.sum(Venta.total), 0).desc())
            .all()
        )
        return [
            {
                "metodo_pago": r.nombre,
                "num_ventas": int(r.num_ventas or 0),
                "total": float(r.total or 0),
            }
            for r in rows
        ]

    def obtener_comparativo_periodos(
        self,
        inicio_actual: date,
        fin_actual: date,
        inicio_anterior: date,
        fin_anterior: date,
    ) -> dict:
        def total_periodo(inicio: date, fin: date) -> dict:
            dt_inicio = datetime.combine(inicio, datetime.min.time())
            dt_fin = datetime.combine(fin, datetime.max.time())
            result = (
                self.db.query(
                    func.count(Venta.id),
                    func.coalesce(func.sum(Venta.total), 0),
                )
                .filter(Venta.fecha >= dt_inicio, Venta.fecha <= dt_fin)
                .first()
            )
            count = int(result[0] or 0)
            total = float(result[1] or 0)
            ticket = total / count if count > 0 else 0
            return {"num_ventas": count, "total_ventas": total, "ticket_promedio": ticket}

        actual = total_periodo(inicio_actual, fin_actual)
        anterior = total_periodo(inicio_anterior, fin_anterior)
        variacion = 0.0
        if anterior["total_ventas"] > 0:
            variacion = (
                (actual["total_ventas"] - anterior["total_ventas"])
                / anterior["total_ventas"]
                * 100
            )
        return {
            "periodo_actual": {
                "inicio": inicio_actual.isoformat(),
                "fin": fin_actual.isoformat(),
                **actual,
            },
            "periodo_anterior": {
                "inicio": inicio_anterior.isoformat(),
                "fin": fin_anterior.isoformat(),
                **anterior,
            },
            "variacion_porcentual": round(variacion, 2),
        }

    def listar_ventas(self, skip: int = 0, limit: int = 50) -> tuple[list[dict], int]:
        total = self.db.query(func.count(Venta.id)).scalar() or 0
        rows = (
            self.db.query(Venta)
            .options(joinedload(Venta.sucursal), joinedload(Venta.metodo_pago))
            .order_by(Venta.fecha.desc())
            .offset(skip)
            .limit(limit)
            .all()
        )
        items = [
            {
                "id": v.id,
                "fecha": v.fecha.isoformat(),
                "total": float(v.total),
                "sucursal": v.sucursal.nombre,
                "metodo_pago": v.metodo_pago.nombre,
            }
            for v in rows
        ]
        return items, int(total)

    def productos_mas_vendidos(
        self, fecha_inicio: date, fecha_fin: date, limit: int = 10
    ) -> list[dict]:
        inicio = datetime.combine(fecha_inicio, datetime.min.time())
        fin = datetime.combine(fecha_fin, datetime.max.time())
        rows = (
            self.db.query(
                Producto.nombre,
                func.sum(DetalleVenta.cantidad).label("cantidad"),
                func.sum(DetalleVenta.subtotal).label("total"),
            )
            .join(DetalleVenta, DetalleVenta.producto_id == Producto.id)
            .join(Venta, Venta.id == DetalleVenta.venta_id)
            .filter(Venta.fecha >= inicio, Venta.fecha <= fin)
            .group_by(Producto.id, Producto.nombre)
            .order_by(func.sum(DetalleVenta.cantidad).desc())
            .limit(limit)
            .all()
        )
        return [
            {
                "producto": r.nombre,
                "cantidad": int(r.cantidad or 0),
                "total": float(r.total or 0),
            }
            for r in rows
        ]

    @staticmethod
    def mes_anterior(inicio: date, fin: date) -> tuple[date, date]:
        delta = fin - inicio
        fin_ant = inicio - timedelta(days=1)
        inicio_ant = fin_ant - delta
        return inicio_ant, fin_ant
