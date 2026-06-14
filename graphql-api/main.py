from fastapi import FastAPI
import strawberry
from strawberry.fastapi import GraphQLRouter
from typing import List, Optional


@strawberry.type
class Categoria:
    id: int
    nombre: str


@strawberry.type
class Producto:
    id: int
    codigo: str
    nombre: str
    stock: int
    precio_venta: float
    categoria: Categoria


categorias = [
    {"id": 1, "nombre": "Electricidad"},
    {"id": 2, "nombre": "Herramientas"},
    {"id": 3, "nombre": "Construcción"}
]

productos = [
    {
        "id": 1,
        "codigo": "ELEC-001",
        "nombre": "Cable calibre 12",
        "stock": 80,
        "precio_venta": 5.00,
        "id_categoria": 1
    },
    {
        "id": 2,
        "codigo": "HERR-001",
        "nombre": "Martillo",
        "stock": 15,
        "precio_venta": 55.00,
        "id_categoria": 2
    },
    {
        "id": 3,
        "codigo": "CONS-001",
        "nombre": "Bolsa de cemento",
        "stock": 35,
        "precio_venta": 75.00,
        "id_categoria": 3
    }
]


def obtener_categoria(id_categoria: int) -> Categoria:
    for categoria in categorias:
        if categoria["id"] == id_categoria:
            return Categoria(
                id=categoria["id"],
                nombre=categoria["nombre"]
            )

    return Categoria(id=0, nombre="Sin categoría")


def convertir_producto(producto: dict) -> Producto:
    return Producto(
        id=producto["id"],
        codigo=producto["codigo"],
        nombre=producto["nombre"],
        stock=producto["stock"],
        precio_venta=producto["precio_venta"],
        categoria=obtener_categoria(producto["id_categoria"])
    )


@strawberry.type
class Query:

    @strawberry.field
    def listar_productos(self) -> List[Producto]:
        return [convertir_producto(producto) for producto in productos]

    @strawberry.field
    def buscar_producto(self, id_producto: int) -> Optional[Producto]:
        for producto in productos:
            if producto["id"] == id_producto:
                return convertir_producto(producto)
        return None


@strawberry.type
class Mutation:

    @strawberry.mutation
    def crear_producto(
        self,
        id: int,
        codigo: str,
        nombre: str,
        stock: int,
        precio_venta: float,
        id_categoria: int
    ) -> Producto:
        nuevo_producto = {
            "id": id,
            "codigo": codigo,
            "nombre": nombre,
            "stock": stock,
            "precio_venta": precio_venta,
            "id_categoria": id_categoria
        }

        productos.append(nuevo_producto)

        return convertir_producto(nuevo_producto)

    @strawberry.mutation
    def actualizar_stock(self, id_producto: int, nuevo_stock: int) -> Optional[Producto]:
        for producto in productos:
            if producto["id"] == id_producto:
                producto["stock"] = nuevo_stock
                return convertir_producto(producto)
        return None


schema = strawberry.Schema(query=Query, mutation=Mutation)

app = FastAPI(
    title="Microservicio GraphQL de Inventario",
    docs_url="/graphql/docs",
    openapi_url="/graphql/openapi.json"
)

graphql_app = GraphQLRouter(schema)
app.include_router(graphql_app, prefix="/graphql")