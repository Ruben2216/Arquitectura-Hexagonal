import pika
import json
import mysql.connector
from datetime import datetime
import os


class RabbitMQConsumer:
    """Consumidor de mensajes de RabbitMQ para órdenes de reparación"""
    
    def __init__(self):
        # Configuración de RabbitMQ con usuario guest visible
        self.rabbitmq_config = {
            "host": "localhost",
            "port": 5678
        }
        
        # Configuración de MySQL
        self.db_config = {
            "host": "localhost",
            "user": "root",
            "password": "1234",
            "database": "tallerMecanico"
        }
        
        self.ticket_file = "/home/jose/6M/Pruebas/taller_Mecanico/ticket.txt"
    
    def get_db(self):
        """Obtener conexión a la base de datos"""
        return mysql.connector.connect(**self.db_config)
    
    def write_ticket(self, maquina: str, error: str, tecnico: str):
        try:
            timestamp = datetime.now()
            ticket_content = f"""
{'--------------------'}
ORDEN DE REPARACIÓN
Fecha: {timestamp}
Máquina: {maquina}
Error: {error}
Técnico Asignado: {tecnico}
"""
            with open(self.ticket_file, 'a', encoding='utf-8') as f:
                f.write(ticket_content)
            
            print(f"  Ticket de reparación creado para máquina: {maquina}")
        except Exception as e:
            print(f"  Error al escribir ticket: {e}")
    
    def callback(self, ch, method, properties, body):
        """Callback para procesar mensajes recibidos"""
        data = json.loads(body.decode('utf-8'))
        action = data.get("action")
        maquina = data.get("maquina")
        error = data.get("error", "")
        tecnico = data.get("tecnico", "")
        
        db = self.get_db()
        cursor = db.cursor()
        
        try:
            if action == "register":
                # Insertar en la base de datos
                cursor.execute(
                    "INSERT INTO reparaciones (maquina, error, tecnico) VALUES (%s, %s, %s)",
                    (maquina, error, tecnico)
                )
                db.commit()
                
                # Escribir en ticket.txt
                self.write_ticket(maquina, error, tecnico)
                
                print(f" [x] Orden de reparación registrada: {maquina}")
            
            elif action == "get_reparaciones":
                cursor.execute("SELECT maquina, error, tecnico FROM reparaciones")
                orders = cursor.fetchall()
                print(" [x] Órdenes de reparación registradas:")
                for order in orders:
                    print(f" - Máquina: {order[0]}, Error: {order[1]}, Técnico: {order[2]}")
            
        except Exception as e:
            print(f" [!] Error: {e}")
        finally:
            cursor.close()
            db.close()
    
    def start_consuming(self):
        """Iniciar el consumo de mensajes"""
        # Conectar a RabbitMQ
        connection = pika.BlockingConnection(
            pika.ConnectionParameters(**self.rabbitmq_config)
        )
        channel = connection.channel()
        
        # Declarar la cola
        channel.queue_declare(queue='taller')
        
        # Configurar el consumidor
        channel.basic_consume(
            queue='taller',
            auto_ack=True,
            on_message_callback=self.callback
        )
        
        print(' [*] Esperando órdenes de reparación. Para salir presiona CTRL+C')
        channel.start_consuming()


if __name__ == "__main__":
    consumer = RabbitMQConsumer()
    consumer.start_consuming()
