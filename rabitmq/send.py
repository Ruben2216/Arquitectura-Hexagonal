import pika

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='localhost', port=5678))
channel = connection.channel()

channel.queue_declare(queue='LIDTS')
mensaje ="Hola soy un alumno UNACHZ"

channel.basic_publish(exchange='',routing_key='LIDTS' , body=mensaje) #routing_key debe coincidir con
print(f" [x] Sent '{mensaje}'".format(mensaje=mensaje))

connection.close()
