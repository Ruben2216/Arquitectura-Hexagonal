from abc import ABC, abstractmethod
from typing import Any


class MessagePublisher(ABC):
    """Puerto (interfaz) para publicar mensajes en RabbitMQ"""
    
    @abstractmethod
    async def publish(self, message: dict, queue_name: str) -> None:
        """Publicar un mensaje en una cola"""
        pass
