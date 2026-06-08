# Manual de Usuario — Chat Reportes IA

## Acceso al sistema

1. Abrir http://localhost:3000
2. Ingresar email y contraseña
3. Tras login exitoso, accede al Dashboard

## Roles

| Rol | Permisos |
|-----|----------|
| **Administrador** | Todo + gestión de usuarios |
| **Analista** | Chat, reportes, dashboard, ventas |
| **Director** | Dashboard ejecutivo, reportes, chat |

## Dashboard

Muestra KPIs en tiempo real:
- Ventas totales y del mes
- Ticket promedio
- Sucursales activas
- Top productos
- Gráficas de barras, líneas y pastel

## Chat IA

Interfaz estilo conversacional. Ejemplos de consultas:

- *Genera el reporte semanal del 1 al 7 de mayo*
- *Muéstrame las ventas por sucursal*
- *¿Cuál fue el método de pago más utilizado?*
- *Compara las ventas de este mes contra el anterior*

La IA consulta datos reales y redacta conclusiones. No modifica la base de datos.

## Reportes PDF

1. Ir a **Reportes**
2. Seleccionar tipo (semanal/mensual)
3. Definir fechas del periodo
4. Clic en **Generar PDF**
5. Esperar estado "completado"
6. Descargar PDF

El PDF incluye KPIs, tablas, gráficas y conclusiones generadas por IA.

## Recuperar contraseña

1. En login, clic en "¿Olvidó su contraseña?"
2. Ingresar email registrado
3. Usar token recibido (en producción por email; en desarrollo en consola del backend)
4. Establecer nueva contraseña

## Cerrar sesión

Botón **Cerrar sesión** en el menú lateral.

## Administración de usuarios (solo Admin)

En **Usuarios** puede crear cuentas con rol Analista, Director o Administrador.
