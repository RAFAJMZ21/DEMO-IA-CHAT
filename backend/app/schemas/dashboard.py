from pydantic import BaseModel


class DashboardResumenResponse(BaseModel):
    ventas_totales: float
    ventas_mes: float
    ticket_promedio: float
    num_sucursales: int
    productos_mas_vendidos: list[dict]


class DashboardGraficasResponse(BaseModel):
    ventas_por_sucursal: list[dict]
    ventas_por_metodo_pago: list[dict]
    ventas_diarias: list[dict]
