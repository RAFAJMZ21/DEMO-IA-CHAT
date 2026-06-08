# Diccionario de Datos

## roles

| Columna | Tipo | Descripción |
|---------|------|-------------|
| id | INT PK | Identificador |
| nombre | VARCHAR(50) | Administrador, Analista, Director |
| descripcion | VARCHAR(255) | Descripción del rol |

## usuarios

| Columna | Tipo | Descripción |
|---------|------|-------------|
| id | INT PK | Identificador |
| rol_id | INT FK | Referencia a roles |
| nombre | VARCHAR(100) | Nombre completo |
| email | VARCHAR(255) UK | Email único |
| password_hash | VARCHAR(255) | Hash bcrypt |
| activo | BOOLEAN | Estado de cuenta |

## sucursales

| Columna | Tipo | Descripción |
|---------|------|-------------|
| id | INT PK | Identificador |
| nombre | VARCHAR(100) | Nombre sucursal |
| ciudad | VARCHAR(100) | Ciudad |
| direccion | VARCHAR(255) | Dirección |
| activa | BOOLEAN | Si está operativa |

## categorias / productos

Catálogo comercial. Productos pertenecen a una categoría.

## metodos_pago

Efectivo, Tarjeta Crédito, Tarjeta Débito, Transferencia.

## ventas / detalle_ventas

Transacciones de venta con líneas de detalle (producto, cantidad, subtotal).

## reportes_generados

Metadatos de PDFs: tipo, periodo, ruta, KPIs snapshot, conclusiones IA, estado.

## historial_chat

Mensajes usuario/asistente por sesión, con intención detectada y metadata.

## auditoria

Log de login, logout, reportes, CRUD usuarios con IP y timestamp.

## Relaciones

- roles 1:N usuarios
- usuarios 1:N historial_chat, reportes_generados, auditoria
- sucursales 1:N ventas
- metodos_pago 1:N ventas
- ventas 1:N detalle_ventas
- productos 1:N detalle_ventas
- categorias 1:N productos
