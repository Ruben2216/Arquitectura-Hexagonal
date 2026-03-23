from typing import List, Optional
from users.application.ports.user_repository import RepositorioUsuario
from users.domain.usuario import Usuario, UsuarioCrear
from users.infrastructure.persistence.database import SesionUsuarios
from users.infrastructure.persistence.modelos import UsuarioModelo


class RepositorioUsuarioMySQL(RepositorioUsuario):
    def crear_usuario(self, datos_usuario: UsuarioCrear) -> Usuario:
        with SesionUsuarios() as sesion:
            nuevo = UsuarioModelo(
                nombre_usuario=datos_usuario.nombre_usuario,
                correo=str(datos_usuario.correo),
                telefono=datos_usuario.telefono,
            )
            sesion.add(nuevo)
            sesion.commit()
            sesion.refresh(nuevo)
            return Usuario(
                id=nuevo.id,
                nombre_usuario=nuevo.nombre_usuario,
                correo=nuevo.correo,
                telefono=nuevo.telefono,
                fecha_creacion=nuevo.fecha_creacion,
            )

    def obtener_usuario_por_id(self, usuario_id: int) -> Optional[Usuario]:
        with SesionUsuarios() as sesion:
            encontrado = sesion.get(UsuarioModelo, usuario_id)
            if not encontrado:
                return None
            return Usuario(
                id=encontrado.id,
                nombre_usuario=encontrado.nombre_usuario,
                correo=encontrado.correo,
                telefono=encontrado.telefono,
                fecha_creacion=encontrado.fecha_creacion,
            )

    def obtener_por_correo(self, correo: str) -> Optional[Usuario]:
        with SesionUsuarios() as sesion:
            encontrado = sesion.query(UsuarioModelo).filter(UsuarioModelo.correo == correo).first()
            if not encontrado:
                return None
            return Usuario(
                id=encontrado.id,
                nombre_usuario=encontrado.nombre_usuario,
                correo=encontrado.correo,
                telefono=encontrado.telefono,
                fecha_creacion=encontrado.fecha_creacion,
            )

    def obtener_usuarios(self) -> List[Usuario]:
        with SesionUsuarios() as sesion:
            filas = sesion.query(UsuarioModelo).order_by(UsuarioModelo.id.asc()).all()
            return [
                Usuario(
                    id=fila.id,
                    nombre_usuario=fila.nombre_usuario,
                    correo=fila.correo,
                    telefono=fila.telefono,
                    fecha_creacion=fila.fecha_creacion,
                )
                for fila in filas
            ]
