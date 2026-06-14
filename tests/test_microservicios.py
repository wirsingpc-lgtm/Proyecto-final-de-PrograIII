import requests


def test_productos_api_funciona():
    respuesta = requests.get("http://localhost:8001/productos")
    assert respuesta.status_code == 200


def test_auth_login_correcto():
    datos = {
        "usuario": "admin",
        "password": "12345"
    }

    respuesta = requests.post("http://localhost:8002/auth/login", json=datos)
    resultado = respuesta.json()

    assert respuesta.status_code == 200
    assert "access_token" in resultado


def test_auth_login_incorrecto():
    datos = {
        "usuario": "admin",
        "password": "incorrecta"
    }

    respuesta = requests.post("http://localhost:8002/auth/login", json=datos)

    assert respuesta.status_code == 401


def test_graphql_listar_productos():
    query = {
        "query": """
        query {
            listarProductos {
                id
                nombre
                stock
            }
        }
        """
    }

    respuesta = requests.post("http://localhost:8003/graphql", json=query)
    resultado = respuesta.json()

    assert respuesta.status_code == 200
    assert "data" in resultado


def test_gateway_productos():
    respuesta = requests.get("http://localhost:8088/productos")
    assert respuesta.status_code == 200


def test_integracion_login_y_verificar_token():
    datos = {
        "usuario": "admin",
        "password": "12345"
    }

    login = requests.post("http://localhost:8002/auth/login", json=datos)
    token = login.json()["access_token"]

    headers = {
        "Authorization": f"Bearer {token}"
    }

    verificar = requests.get("http://localhost:8002/auth/verificar", headers=headers)

    assert verificar.status_code == 200
    assert verificar.json()["usuario"] == "admin"