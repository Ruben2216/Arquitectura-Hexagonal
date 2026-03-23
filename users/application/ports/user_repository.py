from abc import ABC, abstractmethod
from typing import List, Optional
from users.domain.usuario import Usuario, UsuarioCrear


class RepositorioUsuario(ABC):
    @abstractmethod
    def crear_usuario(self, datos_usuario: UsuarioCrear) -> Usuario:
        pass

    @abstractmethod
    def obtener_usuario_por_id(self, usuario_id: int) -> Optional[Usuario]:
        pass

    @abstractmethod
    def obtener_por_correo(self, correo: str) -> Optional[Usuario]:
        pass

    @abstractmethod
    def obtener_usuarios(self) -> List[Usuario]:
        pass
