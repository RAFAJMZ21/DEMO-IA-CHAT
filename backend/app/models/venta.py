from datetime import datetime
from decimal import Decimal

from sqlalchemy import DateTime, ForeignKey, Numeric, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Venta(Base):
    __tablename__ = "ventas"

    id: Mapped[int] = mapped_column(primary_key=True)
    sucursal_id: Mapped[int] = mapped_column(ForeignKey("sucursales.id"))
    metodo_pago_id: Mapped[int] = mapped_column(ForeignKey("metodos_pago.id"))
    fecha: Mapped[datetime] = mapped_column(DateTime, index=True)
    total: Mapped[Decimal] = mapped_column(Numeric(12, 2))
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    sucursal: Mapped["Sucursal"] = relationship(back_populates="ventas")
    metodo_pago: Mapped["MetodoPago"] = relationship(back_populates="ventas")
    detalles: Mapped[list["DetalleVenta"]] = relationship(
        back_populates="venta", cascade="all, delete-orphan"
    )


from app.models.sucursal import Sucursal  # noqa: E402
from app.models.metodo_pago import MetodoPago  # noqa: E402
from app.models.detalle_venta import DetalleVenta  # noqa: E402
