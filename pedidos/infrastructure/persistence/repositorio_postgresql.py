from typing import List, Optional
from pedidos.application.ports.pedido_repository import RepositorioPedido
from pedidos.domain.pedido import Pedido, PedidoCrear
from pedidos.infrastructure.persistence.database import SesionPedidos
from pedidos.infrastructure.persistence.modelos import PedidoModelo


class RepositorioPedidoPostgreSQL(RepositorioPedido):
    def crear_pedido(self, datos_pedido: PedidoCrear) -> Pedido:
        with SesionPedidos() as sesion:
            nuevo = PedidoModelo(
                usuario_id=datos_pedido.usuario_id,
                descripcion=datos_pedido.descripcion,
                cantidad=datos_pedido.cantidad,
            )
            sesion.add(nuevo)
            sesion.commit()
            sesion.refresh(nuevo)
            return Pedido(
                id=nuevo.id,
                usuario_id=nuevo.usuario_id,
                descripcion=nuevo.descripcion,
                cantidad=nuevo.cantidad,
                fecha_creacion=nuevo.fecha_creacion,
            )

    def obtener_pedido_por_id(self, pedido_id: int) -> Optional[Pedido]:
        with SesionPedidos() as sesion:
            encontrado = sesion.get(PedidoModelo, pedido_id)
            if not encontrado:
                return None
            return Pedido(
                id=encontrado.id,
                usuario_id=encontrado.usuario_id,
                descripcion=encontrado.descripcion,
                cantidad=encontrado.cantidad,
                fecha_creacion=encontrado.fecha_creacion,
            )

    def obtener_pedidos_por_usuario_id(self, usuario_id: int) -> List[Pedido]:
        with SesionPedidos() as sesion:
            filas = (
                sesion.query(PedidoModelo)
                .filter(PedidoModelo.usuario_id == usuario_id)
                .order_by(PedidoModelo.id.asc())
                .all()
            )
            return [
                Pedido(
                    id=fila.id,
                    usuario_id=fila.usuario_id,
                    descripcion=fila.descripcion,
                    cantidad=fila.cantidad,
                    fecha_creacion=fila.fecha_creacion,
                )
                for fila in filas
            ]
