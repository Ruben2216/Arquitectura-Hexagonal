from abc import ABC, abstractmethod
from typing import List, Optional
from taller_Mecanico.domain.user import User, UserCreate


class UserRepository(ABC):
    """Puerto (interfaz) para el repositorio de órdenes de reparación"""
    
    @abstractmethod
    def save(self, user_data: UserCreate) -> User:
        """Guardar una nueva orden de reparación"""
        pass
    
    @abstractmethod
    def find_by_id(self, user_id: int) -> Optional[User]:
        """Buscar orden por ID"""
        pass
    
    @abstractmethod
    def find_by_maquina(self, maquina: str) -> Optional[User]:
        """Buscar orden por máquina"""
        pass
    
    @abstractmethod
    def find_all(self) -> List[User]:
        """Obtener todas las órdenes de reparación"""
        pass
