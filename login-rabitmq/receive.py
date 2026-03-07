import pika
import json
import mysql.connector

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="1234",
        database="login_db"
    )

def callback(ch, method, properties, body):
    data = json.loads(body.decode('utf-8'))
    action = data.get("action")
    username = data.get("username")
    password = data.get("password", "")
    
    db = get_db()
    cursor = db.cursor()
    
    try:
        if action == "register":
            cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, password))
            print(f" [x] Usuario registrado: {username}")
        
        elif action == "login":
            cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
            result = cursor.fetchone()
            if result:
                print(f" [x] Login exitoso: {username}")
            else:
                print(f" [x] Login fallido: {username}")
        
        elif action == "delete":
            cursor.execute("DELETE FROM users WHERE username=%s", (username,))
            print(f" [x] Usuario eliminado: {username}")
        
        elif action == "update":
            cursor.execute("UPDATE users SET password=%s WHERE username=%s", (password, username))
            print(f" [x] Usuario actualizado: {username}")

        elif action == "get_users":
            cursor.execute("SELECT username FROM users")
            users = cursor.fetchall()
            print(" [x] Usuarios registrados:")
            for user in users:
                print(f" - {user[0]}")
        
        db.commit()
    except Exception as e:
        print(f" [!] Error: {e}")
    finally:
        cursor.close()
        db.close()

connection = pika.BlockingConnection(pika.ConnectionParameters(host='localhost', port=5678))
channel = connection.channel()
channel.queue_declare(queue='LOGIN')
channel.basic_consume(queue='LOGIN', auto_ack=True, on_message_callback=callback)

print(' [*] Esperando mensajes. Para salir presiona CTRL+C')
channel.start_consuming()
