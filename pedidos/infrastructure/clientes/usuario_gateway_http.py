import os
import httpx
from pedidos.application.ports.usuario_gateway import UsuarioGateway


class UsuarioGatewayHTTP(UsuarioGateway):
    def __init__(self) -> None:
        self.url_base_usuarios = os.getenv("URL_API_USUARIOS", "http://127.0.0.1:8001")

    def existe_usuario(self, usuario_id: int) -> bool:
        respuesta = httpx.get(f"{self.url_base_usuarios}/usuarios/{usuario_id}", timeout=10.0)
        return respuesta.status_code == 200
