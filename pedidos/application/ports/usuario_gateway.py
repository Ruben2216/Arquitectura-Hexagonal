from abc import ABC, abstractmethod


class UsuarioGateway(ABC):
    @abstractmethod
    def existe_usuario(self, usuario_id: int) -> bool:
        pass
