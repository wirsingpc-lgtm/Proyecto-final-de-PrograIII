from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel
from datetime import datetime, timedelta
import jwt

app = FastAPI(
    title="Microservicio de Autenticación",
    docs_url="/auth/docs",
    openapi_url="/auth/openapi.json"
)

SECRET_KEY = "clave_secreta_ferreteria"
ALGORITHM = "HS256"

security = HTTPBearer()

usuarios = [
    {
        "id": 1,
        "usuario": "admin",
        "password": "12345",
        "rol": "ADMIN"
    },
    {
        "id": 2,
        "usuario": "vendedor",
        "password": "12345",
        "rol": "VENDEDOR"
    },
    {
        "id": 3,
        "usuario": "bodega",
        "password": "12345",
        "rol": "BODEGUERO"
    }
]


class LoginRequest(BaseModel):
    usuario: str
    password: str


def crear_token(data: dict):
    datos = data.copy()
    expiracion = datetime.utcnow() + timedelta(hours=2)
    datos.update({"exp": expiracion})
    token = jwt.encode(datos, SECRET_KEY, algorithm=ALGORITHM)
    return token


@app.post("/auth/login")
def login(datos: LoginRequest):
    for usuario in usuarios:
        if usuario["usuario"] == datos.usuario and usuario["password"] == datos.password:
            token = crear_token({
                "id": usuario["id"],
                "usuario": usuario["usuario"],
                "rol": usuario["rol"]
            })

            return {
                "mensaje": "Inicio de sesión correcto",
                "access_token": token,
                "token_type": "bearer",
                "rol": usuario["rol"]
            }

    raise HTTPException(status_code=401, detail="Credenciales incorrectas")


@app.get("/auth/verificar")
def verificar_token(credentials: HTTPAuthorizationCredentials = Depends(security)):
    try:
        token = credentials.credentials

        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])

        return {
            "mensaje": "Token válido",
            "usuario": payload.get("usuario"),
            "rol": payload.get("rol")
        }

    except Exception:
        raise HTTPException(status_code=401, detail="Token inválido o expirado")