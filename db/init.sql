CREATE DATABASE IF NOT EXISTS ferreteria_san_isidro;
USE ferreteria_san_isidro;

CREATE TABLE IF NOT EXISTS usuarios (
    id_usuario INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    usuario VARCHAR(50) NOT NULL UNIQUE,
    password VARCHAR(100) NOT NULL,
    rol ENUM('ADMIN', 'VENDEDOR', 'BODEGUERO') NOT NULL
);

CREATE TABLE IF NOT EXISTS proveedores (
    id_proveedor INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(150) NOT NULL,
    telefono VARCHAR(20),
    direccion VARCHAR(200)
);

CREATE TABLE IF NOT EXISTS categorias (
    id_categoria INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS productos (
    id_producto INT AUTO_INCREMENT PRIMARY KEY,
    codigo VARCHAR(50) NOT NULL UNIQUE,
    nombre VARCHAR(150) NOT NULL,
    descripcion VARCHAR(200) DEFAULT '',
    id_categoria INT NOT NULL,
    id_proveedor INT NULL,
    stock INT NOT NULL DEFAULT 0,
    stock_minimo INT NOT NULL DEFAULT 0,
    precio_compra DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    precio_venta DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (id_categoria) REFERENCES categorias(id_categoria),
    FOREIGN KEY (id_proveedor) REFERENCES proveedores(id_proveedor)
);

CREATE TABLE IF NOT EXISTS compras (
    id_compra INT AUTO_INCREMENT PRIMARY KEY,
    fecha DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    id_proveedor INT NOT NULL,
    id_usuario INT NOT NULL,
    total DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    FOREIGN KEY (id_proveedor) REFERENCES proveedores(id_proveedor),
    FOREIGN KEY (id_usuario) REFERENCES usuarios(id_usuario)
);

CREATE TABLE IF NOT EXISTS detalle_compras (
    id_detalle_compra INT AUTO_INCREMENT PRIMARY KEY,
    id_compra INT NOT NULL,
    id_producto INT NOT NULL,
    cantidad INT NOT NULL,
    precio_compra DECIMAL(10,2) NOT NULL,
    subtotal DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (id_compra) REFERENCES compras(id_compra),
    FOREIGN KEY (id_producto) REFERENCES productos(id_producto)
);

CREATE TABLE IF NOT EXISTS ventas (
    id_venta INT AUTO_INCREMENT PRIMARY KEY,
    fecha DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    id_usuario INT NOT NULL,
    total DECIMAL(10,2) NOT NULL DEFAULT 0.00,
    FOREIGN KEY (id_usuario) REFERENCES usuarios(id_usuario)
);

CREATE TABLE IF NOT EXISTS detalle_ventas (
    id_detalle_venta INT AUTO_INCREMENT PRIMARY KEY,
    id_venta INT NOT NULL,
    id_producto INT NOT NULL,
    cantidad INT NOT NULL,
    precio_venta DECIMAL(10,2) NOT NULL,
    subtotal DECIMAL(10,2) NOT NULL,
    FOREIGN KEY (id_venta) REFERENCES ventas(id_venta),
    FOREIGN KEY (id_producto) REFERENCES productos(id_producto)
);

CREATE TABLE IF NOT EXISTS movimientos_inventario (
    id_movimiento INT AUTO_INCREMENT PRIMARY KEY,
    id_producto INT NOT NULL,
    id_usuario INT NOT NULL,
    tipo_movimiento ENUM('ENTRADA', 'SALIDA', 'AJUSTE') NOT NULL,
    cantidad INT NOT NULL,
    descripcion VARCHAR(200),
    fecha DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (id_producto) REFERENCES productos(id_producto),
    FOREIGN KEY (id_usuario) REFERENCES usuarios(id_usuario)
);

INSERT INTO usuarios (id_usuario, nombre, usuario, password, rol) VALUES
(1, 'Administrador General', 'admin', '12345', 'ADMIN'),
(2, 'Gustavo Pérez', 'vendedor', '12345', 'VENDEDOR'),
(3, 'Encargado de Bodega', 'bodega', '12345', 'BODEGUERO')
ON DUPLICATE KEY UPDATE
nombre = VALUES(nombre),
usuario = VALUES(usuario),
password = VALUES(password),
rol = VALUES(rol);

INSERT INTO proveedores (id_proveedor, nombre, telefono, direccion) VALUES
(1, 'Distribuidora El Constructor', '5555-1111', 'Cobán, Alta Verapaz'),
(2, 'Ferretería Mayorista del Norte', '5555-2222', 'Zona 8, Cobán'),
(3, 'Materiales San Pedro', '5555-3333', 'San Pedro Carchá')
ON DUPLICATE KEY UPDATE
nombre = VALUES(nombre),
telefono = VALUES(telefono),
direccion = VALUES(direccion);

INSERT INTO categorias (id_categoria, nombre) VALUES
(1, 'Electricidad'),
(2, 'Fontanería'),
(3, 'Herramientas'),
(4, 'Pinturas'),
(5, 'Construcción')
ON DUPLICATE KEY UPDATE nombre = VALUES(nombre);

INSERT INTO productos (
    id_producto, codigo, nombre, descripcion, id_categoria, id_proveedor,
    stock, stock_minimo, precio_compra, precio_venta
) VALUES
(1, 'ELEC-001', 'Cable calibre 12', 'Cable eléctrico por metro', 1, 1, 80, 20, 3.50, 5.00),
(2, 'ELEC-002', 'Tomacorriente doble', 'Tomacorriente polarizado blanco', 1, 1, 25, 10, 12.00, 18.00),
(3, 'FONT-001', 'Tubo PVC 1/2', 'Tubo PVC para agua potable', 2, 2, 40, 15, 18.00, 28.00),
(4, 'FONT-002', 'Codo PVC 1/2', 'Accesorio PVC para conexión', 2, 2, 100, 30, 1.00, 2.00),
(5, 'HERR-001', 'Martillo', 'Martillo mango de madera', 3, 3, 15, 5, 35.00, 55.00),
(6, 'HERR-002', 'Destornillador plano', 'Destornillador mediano', 3, 3, 20, 8, 8.00, 15.00),
(7, 'PINT-001', 'Pintura blanca galón', 'Pintura látex blanca', 4, 1, 10, 4, 95.00, 135.00),
(8, 'CONS-001', 'Bolsa de cemento', 'Cemento gris 42.5 kg', 5, 2, 35, 10, 58.00, 75.00)
ON DUPLICATE KEY UPDATE
nombre = VALUES(nombre),
descripcion = VALUES(descripcion),
id_categoria = VALUES(id_categoria),
id_proveedor = VALUES(id_proveedor),
stock = VALUES(stock),
stock_minimo = VALUES(stock_minimo),
precio_compra = VALUES(precio_compra),
precio_venta = VALUES(precio_venta);

INSERT INTO compras (id_compra, fecha, id_proveedor, id_usuario, total) VALUES
(1, '2026-06-01 09:00:00', 1, 1, 700.00),
(2, '2026-06-02 10:30:00', 2, 3, 900.00)
ON DUPLICATE KEY UPDATE total = VALUES(total);

INSERT INTO detalle_compras (id_detalle_compra, id_compra, id_producto, cantidad, precio_compra, subtotal) VALUES
(1, 1, 1, 100, 3.50, 350.00),
(2, 1, 2, 20, 12.00, 240.00),
(3, 2, 8, 15, 58.00, 870.00)
ON DUPLICATE KEY UPDATE subtotal = VALUES(subtotal);

INSERT INTO ventas (id_venta, fecha, id_usuario, total) VALUES
(1, '2026-06-03 14:00:00', 2, 130.00),
(2, '2026-06-04 16:30:00', 2, 83.00)
ON DUPLICATE KEY UPDATE total = VALUES(total);

INSERT INTO detalle_ventas (id_detalle_venta, id_venta, id_producto, cantidad, precio_venta, subtotal) VALUES
(1, 1, 1, 10, 5.00, 50.00),
(2, 1, 5, 1, 55.00, 55.00),
(3, 2, 3, 2, 28.00, 56.00),
(4, 2, 4, 5, 2.00, 10.00)
ON DUPLICATE KEY UPDATE subtotal = VALUES(subtotal);

INSERT INTO movimientos_inventario (
    id_movimiento, id_producto, id_usuario, tipo_movimiento, cantidad, descripcion, fecha
) VALUES
(1, 1, 1, 'ENTRADA', 100, 'Compra inicial de cable calibre 12', '2026-06-01 09:10:00'),
(2, 1, 2, 'SALIDA', 10, 'Venta de cable calibre 12', '2026-06-03 14:10:00'),
(3, 5, 2, 'SALIDA', 1, 'Venta de martillo', '2026-06-03 14:12:00'),
(4, 8, 3, 'ENTRADA', 15, 'Compra de cemento', '2026-06-02 10:40:00')
ON DUPLICATE KEY UPDATE descripcion = VALUES(descripcion);

CREATE OR REPLACE VIEW vista_productos_vendidos AS
SELECT 
    p.codigo,
    p.nombre AS producto,
    dv.cantidad,
    dv.precio_venta,
    dv.subtotal,
    v.fecha
FROM detalle_ventas dv
INNER JOIN productos p ON dv.id_producto = p.id_producto
INNER JOIN ventas v ON dv.id_venta = v.id_venta;

DROP PROCEDURE IF EXISTS productos_stock_bajo;

DELIMITER //
CREATE PROCEDURE productos_stock_bajo()
BEGIN
    SELECT 
        id_producto,
        codigo,
        nombre,
        stock,
        stock_minimo,
        precio_venta
    FROM productos
    WHERE stock <= stock_minimo;
END //
DELIMITER ;