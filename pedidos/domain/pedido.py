from datetime import datetime
from pydantic import BaseModel

class Pedido(BaseModel):
    id: int
    usuario_id: int
    descripcion: str
    cantidad: int
    fecha_creacion: datetime

class PedidoCrear(BaseModel):
    usuario_id: int
    descripcion: str
    cantidad: int
