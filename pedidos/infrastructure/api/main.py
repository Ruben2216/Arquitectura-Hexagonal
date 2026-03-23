from fastapi import FastAPI, HTTPException
from pedidos.application.services.pedido_servicio import PedidoServicio
from pedidos.domain.pedido import PedidoCrear
from pedidos.infrastructure.clientes.usuario_gateway_http import UsuarioGatewayHTTP
from pedidos.infrastructure.persistence.database import BasePedidos, motor_pedidos
from pedidos.infrastructure.persistence.repositorio_postgresql import RepositorioPedidoPostgreSQL


app = FastAPI(title="Servicio de Pedidos")
repositorio_pedido = RepositorioPedidoPostgreSQL()
usuario_gateway = UsuarioGatewayHTTP()
servicio_pedido = PedidoServicio(repositorio_pedido, usuario_gateway)


@app.on_event("startup")
def iniciar_tablas() -> None:
    BasePedidos.metadata.create_all(bind=motor_pedidos)


@app.post("/pedidos", status_code=201)
def crear_pedido(datos_pedido: PedidoCrear):
    try:
        return servicio_pedido.crear_pedido(datos_pedido)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error


@app.get("/pedidos/{usuario_id}")
def obtener_pedidos_por_usuario_id(usuario_id: int):
    try:
        return servicio_pedido.obtener_pedidos_por_usuario_id(usuario_id)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error
