from fastapi import FastAPI, HTTPException
from sqlalchemy.exc import IntegrityError
from users.application.services.user_servicio import ServicioUsuario
from users.domain.usuario import UsuarioCrear
from users.infrastructure.persistence.database import BaseUsuarios, motor_usuarios
from users.infrastructure.persistence.repositorio_mysql import RepositorioUsuarioMySQL


app = FastAPI(title="Servicio de Usuarios")
repositorio_usuario = RepositorioUsuarioMySQL()
servicio_usuario = ServicioUsuario(repositorio_usuario)


@app.on_event("startup")
def iniciar_tablas() -> None:
    BaseUsuarios.metadata.create_all(bind=motor_usuarios)


@app.post("/usuarios", status_code=201)
def crear_usuario(datos_usuario: UsuarioCrear):
    try:
        return servicio_usuario.crear_usuario(datos_usuario)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error
    except IntegrityError as error:
        raise HTTPException(status_code=409, detail="El correo ya existe") from error


@app.get("/usuarios")
def obtener_usuarios():
    return servicio_usuario.obtener_usuarios()


@app.get("/usuarios/{usuario_id}")
def obtener_usuario_por_id(usuario_id: int):
    usuario = servicio_usuario.obtener_usuario_por_id(usuario_id)
    if not usuario:
        raise HTTPException(status_code=404, detail="Usuario no encontrado")
    return usuario
