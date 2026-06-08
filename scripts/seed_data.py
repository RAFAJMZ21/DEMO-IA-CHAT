"""Seed script: generates bcrypt passwords and sample ventas data."""
import random
import sys
from datetime import datetime, timedelta
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "backend"))

import bcrypt
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.config import settings
from app.models.detalle_venta import DetalleVenta
from app.models.producto import Producto
from app.models.usuario import Usuario
from app.models.venta import Venta

PASSWORDS = {
    "admin@empresa.com": "Admin123!",
    "analista@empresa.com": "Analista123!",
    "director@empresa.com": "Director123!",
}


def hash_pw(password: str) -> str:
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt(rounds=12)).decode()


def update_passwords(db):
    for email, password in PASSWORDS.items():
        user = db.query(Usuario).filter(Usuario.email == email).first()
        if user:
            user.password_hash = hash_pw(password)
    db.commit()
    print("Contraseñas actualizadas.")


def generate_ventas(db, count=500):
    if db.query(Venta).count() > 0:
        print("Ventas ya existen, omitiendo.")
        return

    productos = db.query(Producto).all()
    start = datetime(2026, 3, 1)
    end = datetime(2026, 5, 30)

    for _ in range(count):
        fecha = start + timedelta(
            seconds=random.randint(0, int((end - start).total_seconds()))
        )
        sucursal_id = random.randint(1, 5)
        metodo_pago_id = random.choices([1, 2, 3, 4], weights=[30, 35, 25, 10])[0]
        num_items = random.randint(1, 4)
        selected = random.sample(productos, min(num_items, len(productos)))
        total = Decimal("0")
        venta = Venta(
            sucursal_id=sucursal_id,
            metodo_pago_id=metodo_pago_id,
            fecha=fecha,
            total=Decimal("0"),
        )
        db.add(venta)
        db.flush()

        for prod in selected:
            qty = random.randint(1, 3)
            subtotal = prod.precio * qty
            total += subtotal
            db.add(
                DetalleVenta(
                    venta_id=venta.id,
                    producto_id=prod.id,
                    cantidad=qty,
                    precio_unitario=prod.precio,
                    subtotal=subtotal,
                )
            )
        venta.total = total

    db.commit()
    print(f"Generadas {count} ventas de prueba.")


def main():
    engine = create_engine(settings.database_url)
    Session = sessionmaker(bind=engine)
    db = Session()
    try:
        update_passwords(db)
        generate_ventas(db)
    finally:
        db.close()


if __name__ == "__main__":
    main()
