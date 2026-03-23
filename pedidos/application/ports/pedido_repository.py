from abc import ABC, abstractmethod
from typing import List, Optional
from pedidos.domain.pedido import Pedido, PedidoCrear


class RepositorioPedido(ABC):
    @abstractmethod
    def crear_pedido(self, datos_pedido: PedidoCrear) -> Pedido:
        pass

    @abstractmethod
    def obtener_pedido_por_id(self, pedido_id: int) -> Optional[Pedido]:
        pass

    @abstractmethod
    def obtener_pedidos_por_usuario_id(self, usuario_id: int) -> List[Pedido]:
        pass
