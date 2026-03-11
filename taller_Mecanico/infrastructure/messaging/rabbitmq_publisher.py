import aio_pika
import json
from taller_Mecanico.application.ports.message_publisher import MessagePublisher


class RabbitMQPublisher(MessagePublisher):
    """Implementación del publicador de mensajes con RabbitMQ"""
    
    def __init__(self):
        # Configuración de RabbitMQ con usuario guest visible
        self.rabbitmq_url = "amqp://guest:guest@localhost:5678/"
    
    async def publish(self, message: dict, queue_name: str) -> None:
        """Publicar un mensaje en una cola de RabbitMQ"""
        try:
            # Conectar a RabbitMQ
            connection = await aio_pika.connect_robust(self.rabbitmq_url)
            
            async with connection:
                # Crear canal
                channel = await connection.channel()
                
                # Convertir mensaje a JSON
                message_body = json.dumps(message)
                
                # Publicar mensaje
                await channel.default_exchange.publish(
                    aio_pika.Message(
                        body=message_body.encode(),
                        delivery_mode=aio_pika.DeliveryMode.PERSISTENT
                    ),
                    routing_key=queue_name
                )
                
                print(f" [x] Mensaje enviado a {queue_name}: {message}")
        except Exception as e:
            print(f" [!] Error al publicar mensaje: {e}")
            raise
