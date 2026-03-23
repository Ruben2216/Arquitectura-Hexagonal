from datetime import datetime
from pydantic import BaseModel, EmailStr


class Usuario(BaseModel):
    id: int
    nombre_usuario: str
    correo: EmailStr
    telefono: str
    fecha_creacion: datetime


class UsuarioCrear(BaseModel):
    nombre_usuario: str
    correo: EmailStr
    telefono: str