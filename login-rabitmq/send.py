#!/usr/bin/env python
import aio_pika
import json
from fastapi import FastAPI

app = FastAPI()

@app.post("/register/")
async def register_user(username: str, password: str):
    connection = await aio_pika.connect_robust("amqp://guest:guest@localhost:5678/")
    async with connection:
        channel = await connection.channel()
        message = json.dumps({"action": "register", "username": username, "password": password})
        await channel.default_exchange.publish(
            aio_pika.Message(body=message.encode(), delivery_mode=aio_pika.DeliveryMode.PERSISTENT),
            routing_key="LOGIN"
        )
    return {"status": "Registro de usuario en cola", "username": username}

@app.post("/login/")
async def login_user(username: str, password: str):
    connection = await aio_pika.connect_robust("amqp://guest:guest@localhost:5678/")
    async with connection:
        channel = await connection.channel()
        message = json.dumps({"action": "login", "username": username, "password": password})
        await channel.default_exchange.publish(
            aio_pika.Message(body=message.encode(), delivery_mode=aio_pika.DeliveryMode.PERSISTENT),
            routing_key="LOGIN"
        )
    return {"status": "Solicitud de login en cola", "username": username}

@app.delete("/delete/")
async def delete_user(username: str):
    connection = await aio_pika.connect_robust("amqp://guest:guest@localhost:5678/")
    async with connection:
        channel = await connection.channel()
        message = json.dumps({"action": "delete", "username": username})
        await channel.default_exchange.publish(
            aio_pika.Message(body=message.encode(), delivery_mode=aio_pika.DeliveryMode.PERSISTENT),
            routing_key="LOGIN"
        )
    return {"status": "Solicitud de eliminacion en cola", "username": username}

@app.put("/update/")
async def update_user(username: str, new_password: str):
    connection = await aio_pika.connect_robust("amqp://guest:guest@localhost:5678/")
    async with connection:
        channel = await connection.channel()
        message = json.dumps({"action": "update", "username": username, "password": new_password})
        await channel.default_exchange.publish(
            aio_pika.Message(body=message.encode(), delivery_mode=aio_pika.DeliveryMode.PERSISTENT),
            routing_key="LOGIN"
        )
    return {"status": "Solicitud de actualizacion en cola", "username": username}

@app.get("/get_users/")
async def get_users():
    import mysql.connector
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password="1234",
            database="login_db"
        )
        cursor = db.cursor()
        cursor.execute("SELECT username FROM users")
        users = [user[0] for user in cursor.fetchall()]
        cursor.close()
        db.close()
        return {"status": "ok", "users": users}
    except Exception as e:
        return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
