from typing import List, Optional
from users.domain.usuario import Usuario, UsuarioCrear
from users.application.ports.user_repository import RepositorioUsuario


class ServicioUsuario:
    def __init__(self, repositorio: RepositorioUsuario):
        self.repositorio = repositorio

    def crear_usuario(self, datos_usuario: UsuarioCrear) -> Usuario:
        if not datos_usuario.nombre_usuario or not datos_usuario.correo:
            raise ValueError("nombre_usuario y correo son requeridos")
        usuario_existente = self.repositorio.obtener_por_correo(str(datos_usuario.correo))
        if usuario_existente:
            raise ValueError(f"El correo {datos_usuario.correo} ya esta registrado")
        return self.repositorio.crear_usuario(datos_usuario)

    def obtener_usuario_por_id(self, usuario_id: int) -> Optional[Usuario]:
        return self.repositorio.obtener_usuario_por_id(usuario_id)

    def obtener_usuarios(self) -> List[Usuario]:
        return self.repositorio.obtener_usuarios()
    
