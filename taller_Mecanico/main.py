from fastapi import FastAPI, HTTPException
from taller_Mecanico.domain.user import UserCreate
from taller_Mecanico.application.services.user_service import reparacioneservice
from taller_Mecanico.infrastructure.persistence.mysql_repository import MySQLUserRepository
from taller_Mecanico.infrastructure.messaging.rabbitmq_publisher import RabbitMQPublisher

app = FastAPI(title="Taller Mecánico - Órdenes de Reparación")

# Inicializar repositorio MySQL, publicador RabbitMQ y servicio
maquina_repository = MySQLUserRepository()
message_publisher = RabbitMQPublisher()
user_service = reparacioneservice(maquina_repository, message_publisher)




@app.post("/registro-falla/", status_code=201)
async def register_user(user_data: UserCreate):
    try:
        result = await user_service.register_user(user_data)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")


@app.get("/ordenes/")
def get_all_orders():
    """Obtener todas las órdenes de reparación"""
    try:
        reparaciones = user_service.get_all_reparaciones()
        return {"status": "ok", "ordenes": [{"maquina": user.maquina, "error": user.error, "tecnico": user.tecnico} for user in reparaciones]}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")


@app.get("/ordenes/{maquina}")
def get_user(maquina: str):
    """Obtener órdenes de reparación por máquina"""
    try:
        user = user_service.get_user_by_maquina(maquina)
        if not user:
            raise HTTPException(status_code=404, detail="Orden no encontrada")
        return {"maquina": user.maquina, "error": user.error, "tecnico": user.tecnico, "id": user.id}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error interno: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
