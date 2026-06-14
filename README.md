# Sistema Web de Control de Inventario - Ferretería San Isidro

## Proyecto Final - Programación III

## 1. Descripción del proyecto

Este proyecto consiste en el desarrollo de un sistema web de control de inventario para la Ferretería San Isidro. El sistema fue desarrollado utilizando una arquitectura basada en microservicios, con el objetivo de administrar productos, controlar existencias, gestionar usuarios y demostrar el uso de tecnologías modernas como FastAPI, GraphQL, JWT, Docker, MySQL y Traefik.

El sistema permite iniciar sesión, acceder a un panel principal, gestionar productos desde una interfaz web, consultar información mediante GraphQL y verificar los datos almacenados en una base de datos MySQL ejecutada dentro de Docker.

---

## 2. Objetivo general

Desarrollar un sistema web de inventario para una ferretería, utilizando microservicios, API REST, GraphQL, autenticación JWT, base de datos MySQL, Docker, Docker Compose y API Gateway con Traefik.

---

## 3. Tecnologías utilizadas

* Python
* FastAPI
* Pydantic
* JWT
* Strawberry GraphQL
* MySQL
* phpMyAdmin
* HTML
* CSS
* JavaScript
* Docker
* Docker Compose
* Traefik
* Nginx
* Pytest
* Visual Studio Code

---

## 4. Estructura del proyecto

```text
ferreteria_gateway/
├── auth-api/
│   ├── main.py
│   └── Dockerfile
├── productos-api/
│   ├── main.py
│   └── Dockerfile
├── graphql-api/
│   ├── main.py
│   └── Dockerfile
├── frontend/
│   ├── index.html
│   ├── dashboard.html
│   ├── productos.html
│   ├── graphql.html
│   └── Dockerfile
├── db/
│   └── init.sql
├── tests/
│   └── test_microservicios.py
├── docker-compose.yml
├── traefik_dynamic.yml
└── README.md
```

---

## 5. Descripción de carpetas

### auth-api

Contiene el microservicio de autenticación. Este servicio fue desarrollado con FastAPI y permite iniciar sesión mediante usuario y contraseña. Al validar las credenciales, genera un token JWT.

Endpoints principales:

```text
POST /auth/login
GET /auth/verificar
```

---

### productos-api

Contiene el microservicio REST encargado de la gestión de productos. Este servicio se conecta directamente con la base de datos MySQL y permite realizar operaciones CRUD.

Endpoints principales:

```text
GET /productos
POST /productos
GET /productos/{id_producto}
PUT /productos/{id_producto}
DELETE /productos/{id_producto}
```

Este microservicio permite listar, crear, editar y eliminar productos desde el frontend o desde Swagger.

---

### graphql-api

Contiene el microservicio GraphQL desarrollado con Strawberry GraphQL y FastAPI. Permite realizar consultas avanzadas de productos y categorías.

Ruta principal:

```text
/graphql
```

Consultas realizadas:

```graphql
query {
  listarProductos {
    id
    codigo
    nombre
    stock
    precioVenta
    categoria {
      id
      nombre
    }
  }
}
```

```graphql
query {
  buscarProducto(idProducto: 1) {
    id
    codigo
    nombre
    stock
    precioVenta
    categoria {
      nombre
    }
  }
}
```

Mutaciones realizadas:

```graphql
mutation {
  crearProducto(
    id: 4,
    codigo: "HERR-002",
    nombre: "Destornillador",
    stock: 25,
    precioVenta: 18.5,
    idCategoria: 2
  ) {
    id
    codigo
    nombre
    stock
    precioVenta
    categoria {
      nombre
    }
  }
}
```

```graphql
mutation {
  actualizarStock(idProducto: 4, nuevoStock: 40) {
    id
    nombre
    stock
    categoria {
      nombre
    }
  }
}
```

---

### frontend

Contiene la parte visual del sistema. Fue desarrollado con HTML, CSS y JavaScript.

El frontend está dividido en varias páginas:

```text
index.html       → Login del sistema
dashboard.html   → Panel principal
productos.html   → Gestión de productos
graphql.html     → Consulta GraphQL
```

Desde el frontend se puede iniciar sesión, ingresar al panel principal, administrar productos y consultar GraphQL.

---

### db

Contiene el archivo `init.sql`, encargado de crear la base de datos automáticamente dentro del contenedor MySQL.

El archivo crea la base:

```text
ferreteria_san_isidro
```

Y las tablas:

```text
usuarios
proveedores
categorias
productos
compras
detalle_compras
ventas
detalle_ventas
movimientos_inventario
```

También crea:

```text
vista_productos_vendidos
productos_stock_bajo
```

---

### tests

Contiene las pruebas automatizadas realizadas con Pytest.

Archivo:

```text
tests/test_microservicios.py
```

Las pruebas verifican:

* Funcionamiento del microservicio de productos.
* Login correcto.
* Login incorrecto.
* Consulta GraphQL.
* Funcionamiento del Gateway.
* Integración entre login y verificación del token JWT.

Resultado obtenido:

```text
6 passed
```

---

## 6. Arquitectura del sistema

El sistema funciona mediante una arquitectura de microservicios.

Flujo general:

```text
Usuario
   ↓
Frontend
   ↓
Traefik API Gateway
   ↓
Microservicios
   ↓
MySQL
```

Rutas principales gestionadas por Traefik:

```text
/          → frontend
/productos → productos-api
/auth      → auth-api
/graphql   → graphql-api
```

---

## 7. Servicios en Docker Compose

El archivo `docker-compose.yml` levanta los siguientes servicios:

```text
gateway
mysql-db
phpmyadmin
productos-api
auth-api
graphql-api
frontend
```

Cada servicio se ejecuta dentro de su propio contenedor.

---

## 8. Puertos utilizados

```text
Frontend / Gateway     → http://localhost:8088
Traefik Dashboard      → http://localhost:8080
phpMyAdmin Docker      → http://localhost:8081
productos-api          → http://localhost:8001
auth-api               → http://localhost:8002
graphql-api            → http://localhost:8003
MySQL Docker           → localhost:3307
```

---

## 9. Usuario de prueba

Para ingresar al sistema:

```text
Usuario: admin
Contraseña: 12345
```

---

## 10. Ejecución del proyecto

Para ejecutar el proyecto, abrir una terminal en la carpeta principal:

```powershell
cd "C:\Users\UNIVERSIDAD\Desktop\Universidad 5to\Proyectos\Proyecto-Ferreteria-San-Isidro\ProgramacionIII\ferreteria_gateway"
```

Luego ejecutar:

```powershell
docker compose up --build
```

Este comando construye y levanta todos los contenedores del sistema.

---

## 11. Detener el proyecto

Para detener los contenedores:

```powershell
docker compose down
```

Para detener y eliminar también el volumen de la base de datos:

```powershell
docker compose down -v
```

---

## 12. Accesos principales

Login del sistema:

```text
http://localhost:8088
```

Panel principal:

```text
http://localhost:8088/dashboard.html
```

Gestión de productos:

```text
http://localhost:8088/productos.html
```

Consulta GraphQL visual:

```text
http://localhost:8088/graphql.html
```

Panel GraphQL:

```text
http://localhost:8088/graphql
```

Swagger productos:

```text
http://localhost:8088/productos/docs
```

Swagger autenticación:

```text
http://localhost:8088/auth/docs
```

phpMyAdmin:

```text
http://localhost:8081
```

Traefik Dashboard:

```text
http://localhost:8080
```

---

## 13. Base de datos

La base de datos se ejecuta en un contenedor MySQL llamado:

```text
mysql-db
```

Se puede administrar visualmente desde phpMyAdmin:

```text
http://localhost:8081
```

Credenciales de phpMyAdmin:

```text
Usuario: root
Contraseña: root
```

La base de datos utilizada es:

```text
ferreteria_san_isidro
```

---

## 14. Gestión de productos

La página `productos.html` permite:

* Listar productos registrados en MySQL.
* Agregar nuevos productos.
* Editar productos existentes.
* Eliminar productos.
* Verificar los cambios directamente en phpMyAdmin.

El flujo es:

```text
productos.html
   ↓
/productos
   ↓
productos-api
   ↓
mysql-db
```

---

## 15. Autenticación JWT

El login del sistema consume el microservicio `auth-api`.

Cuando el usuario inicia sesión correctamente, el sistema genera un token JWT y redirige al panel principal.

Endpoint utilizado:

```text
POST /auth/login
```

El token puede verificarse con:

```text
GET /auth/verificar
```

---

## 16. GraphQL

El microservicio GraphQL permite consultar productos y categorías relacionadas.

Se puede acceder al panel GraphQL en:

```text
http://localhost:8088/graphql
```

También existe una página visual:

```text
http://localhost:8088/graphql.html
```

Esta sección demuestra el uso de consultas avanzadas mediante GraphQL.

---

## 17. API Gateway

Se utilizó Traefik como API Gateway.

Traefik permite centralizar las rutas del sistema para no depender de varios puertos separados. El usuario entra por:

```text
http://localhost:8088
```

Y Traefik redirige las peticiones al microservicio correspondiente.

Ejemplo:

```text
/productos → productos-api
/auth      → auth-api
/graphql   → graphql-api
/          → frontend
```

---

## 18. Pruebas automatizadas

Para ejecutar las pruebas:

```powershell
python -m pytest
```

Resultado obtenido:

```text
6 passed
```

Las pruebas demuestran que los servicios principales funcionan correctamente.

---

## 19. Evidencias del proyecto

Para documentar el funcionamiento se pueden tomar capturas de:

* Login funcionando.
* Dashboard principal.
* Gestión de productos.
* Producto agregado desde la página.
* Producto editado desde la página.
* Producto eliminado desde la página.
* phpMyAdmin mostrando los cambios.
* Swagger de productos.
* Swagger de autenticación.
* Panel GraphQL.
* Dashboard de Traefik.
* Resultado de Pytest.

---

## 20. Explicación general del funcionamiento

El usuario ingresa al sistema desde el login. Al iniciar sesión, el frontend consume el microservicio de autenticación, el cual valida las credenciales y genera un token JWT. Luego el usuario accede al panel principal, desde donde puede ingresar a la gestión de productos.

Cuando se agrega, edita o elimina un producto, el frontend envía una petición al API Gateway. Traefik recibe la solicitud y la redirige al microservicio `productos-api`. Este microservicio procesa la petición y se comunica con la base de datos MySQL para guardar, modificar, eliminar o consultar los datos.

Además, el sistema cuenta con un microservicio GraphQL para consultas avanzadas y con phpMyAdmin para verificar visualmente la información almacenada en la base de datos.

---

## 21. Conclusión

El proyecto cumple con los requerimientos de Programación III porque implementa una solución web basada en microservicios, integra FastAPI, GraphQL, autenticación JWT, Docker, Docker Compose, Traefik, MySQL, phpMyAdmin, frontend web y pruebas automatizadas.

El sistema no solo demuestra conceptos técnicos, sino que también funciona como una aplicación real de inventario para una ferretería, permitiendo administrar productos conectados directamente a una base de datos.
