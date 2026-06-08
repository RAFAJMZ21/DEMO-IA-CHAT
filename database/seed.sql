-- Seed data for Chat Reportes IA
USE iachat_db;

-- Roles
INSERT INTO roles (id, nombre, descripcion) VALUES
(1, 'Administrador', 'Acceso total al sistema'),
(2, 'Analista', 'Consultas, chat IA y reportes'),
(3, 'Director', 'Dashboard ejecutivo y reportes');

-- Usuarios (password: Admin123!, Analista123!, Director123!)
-- bcrypt hash generated with cost 12
INSERT INTO usuarios (id, rol_id, nombre, email, password_hash, activo) VALUES
(1, 1, 'Admin Sistema', 'admin@empresa.com', '$2b$12$De0Pw5dA7enAzLOIjjTy2e5UCK1SdgyDz.piP9DoeqdRWNJJldBl6', TRUE),
(2, 2, 'Ana Analista', 'analista@empresa.com', '$2b$12$wCUzjl5aPR1UEuFwuHA15eUyv31Fjb8Ezvxmtl4Tic8iI0F5Fxb/a', TRUE),
(3, 3, 'Diego Director', 'director@empresa.com', '$2b$12$XubzJabWslPcE88azAYoUuC5G6h9fBOwdxEjfSxoIuNUFCVjDNXRe', TRUE);

-- Sucursales
INSERT INTO sucursales (id, nombre, ciudad, direccion, activa) VALUES
(1, 'Centro', 'Ciudad de México', 'Av. Juárez 100', TRUE),
(2, 'Norte', 'Monterrey', 'Av. Constitución 200', TRUE),
(3, 'Sur', 'Guadalajara', 'Av. López Mateos 300', TRUE),
(4, 'Oriente', 'Puebla', 'Blvd. 5 de Mayo 400', TRUE),
(5, 'Poniente', 'Querétaro', 'Av. Universidad 500', TRUE);

-- Categorias
INSERT INTO categorias (id, nombre, descripcion) VALUES
(1, 'Electrónica', 'Dispositivos electrónicos'),
(2, 'Ropa', 'Vestimenta y accesorios'),
(3, 'Hogar', 'Artículos para el hogar'),
(4, 'Deportes', 'Equipamiento deportivo');

-- Productos
INSERT INTO productos (id, categoria_id, nombre, precio, activo) VALUES
(1, 1, 'Laptop Pro 15', 25999.00, TRUE),
(2, 1, 'Smartphone X', 12999.00, TRUE),
(3, 1, 'Audífonos BT', 1999.00, TRUE),
(4, 1, 'Tablet 10"', 8999.00, TRUE),
(5, 1, 'Monitor 27"', 6499.00, TRUE),
(6, 2, 'Camisa Formal', 899.00, TRUE),
(7, 2, 'Pantalón Casual', 799.00, TRUE),
(8, 2, 'Zapatos Deportivos', 1499.00, TRUE),
(9, 2, 'Chamarra Invierno', 2199.00, TRUE),
(10, 2, 'Vestido Ejecutivo', 1299.00, TRUE),
(11, 3, 'Sofá 3 plazas', 15999.00, TRUE),
(12, 3, 'Mesa Comedor', 8999.00, TRUE),
(13, 3, 'Lámpara LED', 599.00, TRUE),
(14, 3, 'Sartenes Set', 1299.00, TRUE),
(15, 3, 'Colchón Queen', 11999.00, TRUE),
(16, 4, 'Bicicleta MTB', 18999.00, TRUE),
(17, 4, 'Mancuernas Set', 2499.00, TRUE),
(18, 4, 'Balón Fútbol', 499.00, TRUE),
(19, 4, 'Raqueta Tenis', 1799.00, TRUE),
(20, 4, 'Trotadora', 22999.00, TRUE);

-- Metodos de pago
INSERT INTO metodos_pago (id, nombre, descripcion) VALUES
(1, 'Efectivo', 'Pago en efectivo'),
(2, 'Tarjeta Crédito', 'Tarjeta de crédito'),
(3, 'Tarjeta Débito', 'Tarjeta de débito'),
(4, 'Transferencia', 'Transferencia bancaria');
