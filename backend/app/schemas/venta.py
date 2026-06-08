from pydantic import BaseModel


class VentaOut(BaseModel):
    id: int
    fecha: str
    total: float
    sucursal: str
    metodo_pago: str


class VentasListResponse(BaseModel):
    items: list[VentaOut]
    total: int
    skip: int
    limit: int
