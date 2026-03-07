#!/usr/bin/env python
import aio_pika
from fastapi import FastAPI

app = FastAPI()

@app.post("/send/")
async def send_message(message: str):
    
    connection = await aio_pika.connect_robust("amqp://guest:guest@localhost:5678/")
    async with connection:
        channel = await connection.channel()
        await channel.default_exchange.publish(
            aio_pika.Message(
                body=message.encode(),
                delivery_mode=aio_pika.DeliveryMode.PERSISTENT
            ),
            routing_key="LIDTS"
        )
    return {"status": "Message queued", "message": message}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)  