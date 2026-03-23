from typing import List
from pedidos.domain.pedido import Pedido, PedidoCrear
from pedidos.application.ports.pedido_repository import RepositorioPedido
from pedidos.application.ports.usuario_gateway import UsuarioGateway


class PedidoServicio:
    def __init__(self, repositorio: RepositorioPedido, usuario_gateway: UsuarioGateway):
        self.repositorio = repositorio
        self.usuario_gateway = usuario_gateway

    def crear_pedido(self, datos_pedido: PedidoCrear) -> Pedido:
        if datos_pedido.usuario_id <= 0:
            raise ValueError("usuario_id invalido")
        if not self.usuario_gateway.existe_usuario(datos_pedido.usuario_id):
            raise ValueError("El usuario no existe")
        if not datos_pedido.descripcion:
            raise ValueError("descripcion es requerida")
        if datos_pedido.cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor a 0")
        return self.repositorio.crear_pedido(datos_pedido)

    def obtener_pedido_por_id(self, pedido_id: int) -> Pedido | None:
        return self.repositorio.obtener_pedido_por_id(pedido_id)

    def obtener_pedidos_por_usuario_id(self, usuario_id: int) -> List[Pedido]:
        if usuario_id <= 0:
            raise ValueError("usuario_id invalido")
        if not self.usuario_gateway.existe_usuario(usuario_id):
            raise ValueError("El usuario no existe")
        return self.repositorio.obtener_pedidos_por_usuario_id(usuario_id)
