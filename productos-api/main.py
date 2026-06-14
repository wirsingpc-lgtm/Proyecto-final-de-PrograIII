from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import mysql.connector
from mysql.connector import Error


app = FastAPI(
    title="Microservicio de Inventario",
    docs_url="/productos/docs",
    openapi_url="/productos/openapi.json"
)


def obtener_conexion():
    try:
        conexion = mysql.connector.connect(
            host="mysql-db",
            user="root",
            password="root",
            database="ferreteria_san_isidro"
        )
        return conexion
    except Error as error:
        raise HTTPException(status_code=500, detail=f"Error de conexión a la base de datos: {error}")


class ProductoCrear(BaseModel):
    codigo: str
    nombre: str
    id_categoria: int
    stock: int
    precio_venta: float


class ProductoActualizar(BaseModel):
    codigo: str
    nombre: str
    id_categoria: int
    stock: int
    precio_venta: float


class ProveedorCrear(BaseModel):
    nombre: str
    telefono: Optional[str] = ""
    direccion: Optional[str] = ""


class ProveedorActualizar(BaseModel):
    nombre: str
    telefono: Optional[str] = ""
    direccion: Optional[str] = ""


# =========================
# PRODUCTOS
# =========================

@app.get("/productos")
def listar_productos():
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    consulta = """
        SELECT 
            p.id_producto,
            p.codigo,
            p.nombre,
            p.descripcion,
            c.nombre AS categoria,
            p.id_categoria,
            p.id_proveedor,
            p.stock,
            p.stock_minimo,
            p.precio_compra,
            p.precio_venta
        FROM productos p
        INNER JOIN categorias c ON p.id_categoria = c.id_categoria
        ORDER BY p.id_producto;
    """

    cursor.execute(consulta)
    productos = cursor.fetchall()

    cursor.close()
    conexion.close()

    return productos


@app.get("/productos/{id_producto}")
def obtener_producto(id_producto: int):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    consulta = """
        SELECT 
            p.id_producto,
            p.codigo,
            p.nombre,
            p.descripcion,
            c.nombre AS categoria,
            p.id_categoria,
            p.id_proveedor,
            p.stock,
            p.stock_minimo,
            p.precio_compra,
            p.precio_venta
        FROM productos p
        INNER JOIN categorias c ON p.id_categoria = c.id_categoria
        WHERE p.id_producto = %s;
    """

    cursor.execute(consulta, (id_producto,))
    producto = cursor.fetchone()

    cursor.close()
    conexion.close()

    if producto is None:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    return producto


@app.post("/productos")
def crear_producto(producto: ProductoCrear):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    try:
        consulta = """
            INSERT INTO productos (
                codigo, nombre, id_categoria, stock, precio_venta
            )
            VALUES (%s, %s, %s, %s, %s);
        """

        valores = (
            producto.codigo,
            producto.nombre,
            producto.id_categoria,
            producto.stock,
            producto.precio_venta
        )

        cursor.execute(consulta, valores)
        conexion.commit()

        id_nuevo = cursor.lastrowid

        cursor.close()
        conexion.close()

        return {
            "mensaje": "Producto creado correctamente en la base de datos",
            "id_producto": id_nuevo
        }

    except Error as error:
        conexion.rollback()
        cursor.close()
        conexion.close()
        raise HTTPException(status_code=400, detail=f"Error al crear producto: {error}")


@app.put("/productos/{id_producto}")
def actualizar_producto(id_producto: int, producto: ProductoActualizar):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    consulta = """
        UPDATE productos
        SET codigo = %s,
            nombre = %s,
            id_categoria = %s,
            stock = %s,
            precio_venta = %s
        WHERE id_producto = %s;
    """

    valores = (
        producto.codigo,
        producto.nombre,
        producto.id_categoria,
        producto.stock,
        producto.precio_venta,
        id_producto
    )

    cursor.execute(consulta, valores)
    conexion.commit()

    filas_afectadas = cursor.rowcount

    cursor.close()
    conexion.close()

    if filas_afectadas == 0:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    return {"mensaje": "Producto actualizado correctamente en la base de datos"}


@app.delete("/productos/{id_producto}")
def eliminar_producto(id_producto: int):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    try:
        cursor.execute("DELETE FROM productos WHERE id_producto = %s;", (id_producto,))
        conexion.commit()

        filas_afectadas = cursor.rowcount

        cursor.close()
        conexion.close()

        if filas_afectadas == 0:
            raise HTTPException(status_code=404, detail="Producto no encontrado")

        return {"mensaje": "Producto eliminado correctamente de la base de datos"}

    except Error as error:
        conexion.rollback()
        cursor.close()
        conexion.close()
        raise HTTPException(
            status_code=400,
            detail=f"No se puede eliminar el producto porque puede estar relacionado con compras, ventas o movimientos: {error}"
        )


# =========================
# PROVEEDORES
# =========================

@app.get("/proveedores")
def listar_proveedores():
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute("""
        SELECT id_proveedor, nombre, telefono, direccion
        FROM proveedores
        ORDER BY id_proveedor;
    """)

    proveedores = cursor.fetchall()

    cursor.close()
    conexion.close()

    return proveedores


@app.get("/proveedores/{id_proveedor}")
def obtener_proveedor(id_proveedor: int):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute("""
        SELECT id_proveedor, nombre, telefono, direccion
        FROM proveedores
        WHERE id_proveedor = %s;
    """, (id_proveedor,))

    proveedor = cursor.fetchone()

    cursor.close()
    conexion.close()

    if proveedor is None:
        raise HTTPException(status_code=404, detail="Proveedor no encontrado")

    return proveedor


@app.post("/proveedores")
def crear_proveedor(proveedor: ProveedorCrear):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    try:
        cursor.execute("""
            INSERT INTO proveedores (nombre, telefono, direccion)
            VALUES (%s, %s, %s);
        """, (
            proveedor.nombre,
            proveedor.telefono,
            proveedor.direccion
        ))

        conexion.commit()
        id_nuevo = cursor.lastrowid

        cursor.close()
        conexion.close()

        return {
            "mensaje": "Proveedor creado correctamente",
            "id_proveedor": id_nuevo
        }

    except Error as error:
        conexion.rollback()
        cursor.close()
        conexion.close()
        raise HTTPException(status_code=400, detail=f"Error al crear proveedor: {error}")


@app.put("/proveedores/{id_proveedor}")
def actualizar_proveedor(id_proveedor: int, proveedor: ProveedorActualizar):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute("""
        UPDATE proveedores
        SET nombre = %s,
            telefono = %s,
            direccion = %s
        WHERE id_proveedor = %s;
    """, (
        proveedor.nombre,
        proveedor.telefono,
        proveedor.direccion,
        id_proveedor
    ))

    conexion.commit()
    filas_afectadas = cursor.rowcount

    cursor.close()
    conexion.close()

    if filas_afectadas == 0:
        raise HTTPException(status_code=404, detail="Proveedor no encontrado")

    return {"mensaje": "Proveedor actualizado correctamente"}


@app.delete("/proveedores/{id_proveedor}")
def eliminar_proveedor(id_proveedor: int):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    try:
        cursor.execute("DELETE FROM proveedores WHERE id_proveedor = %s;", (id_proveedor,))
        conexion.commit()

        filas_afectadas = cursor.rowcount

        cursor.close()
        conexion.close()

        if filas_afectadas == 0:
            raise HTTPException(status_code=404, detail="Proveedor no encontrado")

        return {"mensaje": "Proveedor eliminado correctamente"}

    except Error as error:
        conexion.rollback()
        cursor.close()
        conexion.close()
        raise HTTPException(
            status_code=400,
            detail=f"No se puede eliminar el proveedor porque está relacionado con productos o compras: {error}"
        )


# =========================
# REPORTES BÁSICOS
# =========================

@app.get("/reportes/stock-bajo")
def reporte_stock_bajo():
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute("""
        SELECT id_producto, codigo, nombre, stock, stock_minimo, precio_venta
        FROM productos
        WHERE stock <= stock_minimo
        ORDER BY stock ASC;
    """)

    datos = cursor.fetchall()

    cursor.close()
    conexion.close()

    return datos


@app.get("/reportes/valor-inventario")
def reporte_valor_inventario():
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute("""
        SELECT SUM(stock * precio_venta) AS valor_total_inventario
        FROM productos;
    """)

    dato = cursor.fetchone()

    cursor.close()
    conexion.close()

    return dato


@app.get("/reportes/productos-vendidos")
def reporte_productos_vendidos():
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute("""
        SELECT *
        FROM vista_productos_vendidos;
    """)

    datos = cursor.fetchall()

    cursor.close()
    conexion.close()

    return datos

# USUARIOS


class UsuarioCrear(BaseModel):
    nombre: str
    usuario: str
    password: str
    rol: str


class UsuarioActualizar(BaseModel):
    nombre: str
    usuario: str
    password: str
    rol: str


@app.get("/usuarios")
def listar_usuarios():
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute("""
        SELECT id_usuario, nombre, usuario, password, rol
        FROM usuarios
        ORDER BY id_usuario;
    """)

    usuarios = cursor.fetchall()

    cursor.close()
    conexion.close()

    return usuarios


@app.get("/usuarios/{id_usuario}")
def obtener_usuario(id_usuario: int):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute("""
        SELECT id_usuario, nombre, usuario, password, rol
        FROM usuarios
        WHERE id_usuario = %s;
    """, (id_usuario,))

    usuario = cursor.fetchone()

    cursor.close()
    conexion.close()

    if usuario is None:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")

    return usuario


@app.post("/usuarios")
def crear_usuario(usuario: UsuarioCrear):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    try:
        cursor.execute("""
            INSERT INTO usuarios (nombre, usuario, password, rol)
            VALUES (%s, %s, %s, %s);
        """, (
            usuario.nombre,
            usuario.usuario,
            usuario.password,
            usuario.rol
        ))

        conexion.commit()
        id_nuevo = cursor.lastrowid

        cursor.close()
        conexion.close()

        return {
            "mensaje": "Usuario creado correctamente",
            "id_usuario": id_nuevo
        }

    except Error as error:
        conexion.rollback()
        cursor.close()
        conexion.close()
        raise HTTPException(status_code=400, detail=f"Error al crear usuario: {error}")


@app.put("/usuarios/{id_usuario}")
def actualizar_usuario(id_usuario: int, usuario: UsuarioActualizar):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    try:
        cursor.execute("""
            UPDATE usuarios
            SET nombre = %s,
                usuario = %s,
                password = %s,
                rol = %s
            WHERE id_usuario = %s;
        """, (
            usuario.nombre,
            usuario.usuario,
            usuario.password,
            usuario.rol,
            id_usuario
        ))

        conexion.commit()
        filas_afectadas = cursor.rowcount

        cursor.close()
        conexion.close()

        if filas_afectadas == 0:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")

        return {"mensaje": "Usuario actualizado correctamente"}

    except Error as error:
        conexion.rollback()
        cursor.close()
        conexion.close()
        raise HTTPException(status_code=400, detail=f"Error al actualizar usuario: {error}")


@app.delete("/usuarios/{id_usuario}")
def eliminar_usuario(id_usuario: int):
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    try:
        cursor.execute("DELETE FROM usuarios WHERE id_usuario = %s;", (id_usuario,))
        conexion.commit()

        filas_afectadas = cursor.rowcount

        cursor.close()
        conexion.close()

        if filas_afectadas == 0:
            raise HTTPException(status_code=404, detail="Usuario no encontrado")

        return {"mensaje": "Usuario eliminado correctamente"}

    except Error as error:
        conexion.rollback()
        cursor.close()
        conexion.close()
        raise HTTPException(
            status_code=400,
            detail=f"No se puede eliminar el usuario porque puede estar relacionado con ventas, compras o movimientos: {error}"
        )
    # =========================
# COMPRAS
# =========================

class CompraCrear(BaseModel):
    id_proveedor: int
    id_producto: int
    cantidad: int
    precio_compra: float
    id_usuario: Optional[int] = 1


@app.get("/compras")
def listar_compras():
    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    cursor.execute("""
        SELECT 
            c.id_compra,
            p.nombre AS proveedor,
            u.nombre AS usuario,
            c.fecha,
            c.total
        FROM compras c
        INNER JOIN proveedores p ON c.id_proveedor = p.id_proveedor
        INNER JOIN usuarios u ON c.id_usuario = u.id_usuario
        ORDER BY c.id_compra DESC;
    """)

    compras = cursor.fetchall()

    cursor.close()
    conexion.close()

    return compras


@app.post("/compras")
def registrar_compra(compra: CompraCrear):
    if compra.cantidad <= 0:
        raise HTTPException(status_code=400, detail="La cantidad debe ser mayor a cero")

    conexion = obtener_conexion()
    cursor = conexion.cursor(dictionary=True)

    try:
        total = compra.cantidad * compra.precio_compra

        cursor.execute("""
            INSERT INTO compras (id_proveedor, id_usuario, total)
            VALUES (%s, %s, %s);
        """, (
            compra.id_proveedor,
            compra.id_usuario,
            total
        ))

        id_compra = cursor.lastrowid

        cursor.execute("""
            INSERT INTO detalle_compras (
                id_compra, id_producto, cantidad, precio_compra, subtotal
            )
            VALUES (%s, %s, %s, %s, %s);
        """, (
            id_compra,
            compra.id_producto,
            compra.cantidad,
            compra.precio_compra,
            total
        ))

        cursor.execute("""
            UPDATE productos
            SET stock = stock + %s,
                precio_compra = %s
            WHERE id_producto = %s;
        """, (
            compra.cantidad,
            compra.precio_compra,
            compra.id_producto
        ))

        cursor.execute("""
            INSERT INTO movimientos_inventario (
                id_producto, tipo_movimiento, cantidad, descripcion
            )
            VALUES (%s, 'ENTRADA', %s, %s);
        """, (
            compra.id_producto,
            compra.cantidad,
            'Entrada de producto por compra'
        ))

        conexion.commit()

        cursor.close()
        conexion.close()

        return {
            "mensaje": "Compra registrada correctamente y stock actualizado",
            "id_compra": id_compra,
            "total": total
        }

    except Error as error:
        conexion.rollback()
        cursor.close()
        conexion.close()
        raise HTTPException(status_code=400, detail=f"Error al registrar compra: {error}")