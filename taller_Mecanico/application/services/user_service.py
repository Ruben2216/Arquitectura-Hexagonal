from typing import List, Optional
from taller_Mecanico.domain.user import User, UserCreate
from taller_Mecanico.application.ports.user_repository import UserRepository
from taller_Mecanico.application.ports.message_publisher import MessagePublisher


class reparacioneservice:
    """Servicio de aplicación, implementa la lógica de negocio en casos de uso"""
    
    def __init__(self, repository: UserRepository, message_publisher: MessagePublisher = None):
        self.repository = repository
        self.message_publisher = message_publisher

    async def register_user(self, user_data: UserCreate) -> dict:
        """Caso de uso: registrar una nueva falla (crea orden de reparación)"""
        if not user_data.maquina or not user_data.error or not user_data.tecnico:
            raise ValueError("Máquina, error y técnico son requeridos")
        
        # Verificar la unicidad de la máquina
        existing_user = self.repository.find_by_maquina(user_data.maquina)
        if existing_user:
            raise ValueError(f"Ya existe una orden para la máquina {user_data.maquina}")
        
        # Publicar mensaje en RabbitMQ
        if self.message_publisher:
            message = {
                "action": "register",
                "maquina": user_data.maquina,
                "error": user_data.error,
                "tecnico": user_data.tecnico
            }
            await self.message_publisher.publish(message, "LOGIN")
        
        return {"status": "Orden de reparación creada", "maquina": user_data.maquina}

    def get_all_reparaciones(self) -> List[User]:
        """Caso de uso: obtener todas las órdenes de reparación"""
        return self.repository.find_all()

    def get_user_by_maquina(self, maquina: str) -> Optional[User]:
        """Caso de uso: obtener una orden de reparación por máquina"""
        return self.repository.find_by_maquina(maquina)
