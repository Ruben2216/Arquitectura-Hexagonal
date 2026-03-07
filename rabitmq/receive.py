import pika

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='localhost', port=5678))
channel = connection.channel()

channel.queue_declare(queue='LIDTS')


def callback(ch, method, properties, body):
    mensaje = body.decode('utf-8')

    print(f" [x] Received {mensaje}")
    with open("mensajes recibidos.txt", "a", encoding="utf-8") as file: #"a" es de append, para agregar al final del archivo sin borrar lo anterior
        file.write(f"{mensaje} \n")

channel.basic_consume(queue='LIDTS',auto_ack=True, on_message_callback=callback)

print(' [*] Waiting for messages. To exit press CTRL+C')
channel.start_consuming()
