#!/usr/bin/env python
"""Consumer de RabbitMQ para procesar órdenes de reparación del taller mecánico"""
from taller_Mecanico.infrastructure.messaging.rabbitmq_consumer import RabbitMQConsumer

# Procesa las órdenes de reparación y crea tickets en ticket.txt

if __name__ == "__main__":
    print("=== Iniciando Consumer de RabbitMQ ===")
    print("Sistema: Taller Mecánico - Órdenes de Reparación")
    print("Conexión a RabbitMQ: localhost:5678")
    print("Salida: archivo ticket.txt")
    print("\n")

    consumer = RabbitMQConsumer()
    consumer.start_consuming()
