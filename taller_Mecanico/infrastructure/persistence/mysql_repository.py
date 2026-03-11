from typing import List, Optional
from datetime import datetime
import mysql.connector
from taller_Mecanico.domain.user import User, UserCreate
from taller_Mecanico.application.ports.user_repository import UserRepository


class MySQLUserRepository(UserRepository):
    """Implementación del repositorio con MySQL"""
    
    def __init__(self):
        # Configuración de conexión a la base de datos
        self.db_config = {
            "host": "localhost",
            "user": "root",
            "password": "1234",
            "database": "tallerMecanico"
        }
    
    def _get_connection(self):
        """Obtener conexión a la base de datos"""
        return mysql.connector.connect(**self.db_config)
    
    def save(self, user_data: UserCreate) -> User:
        """Guardar una nueva orden de reparación en la base de datos"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute(
                "INSERT INTO reparaciones (maquina, error, tecnico) VALUES (%s, %s, %s)",
                (user_data.maquina, user_data.error, user_data.tecnico)
            )
            conn.commit()
            user_id = cursor.lastrowid
            
            # Retornar la orden creada
            return User(
                id=user_id,
                maquina=user_data.maquina,
                error=user_data.error,
                tecnico=user_data.tecnico,
                created_at=datetime.now()
            )
        finally:
            cursor.close()
            conn.close()
    
    def find_by_id(self, user_id: int) -> Optional[User]:
        """Buscar orden por ID"""
        conn = self._get_connection()
        cursor = conn.cursor(dictionary=True)
        
        try:
            cursor.execute("SELECT * FROM reparaciones WHERE id = %s", (user_id,))
            result = cursor.fetchone()
            
            if result:
                return User(
                    id=result['id'],
                    maquina=result['maquina'],
                    error=result['error'],
                    tecnico=result['tecnico'],
                    created_at=datetime.now()
                )
            return None
        finally:
            cursor.close()
            conn.close()
    
    def find_by_maquina(self, maquina: str) -> Optional[User]:
        """Buscar orden por máquina"""
        conn = self._get_connection()
        cursor = conn.cursor(dictionary=True)
        
        try:
            cursor.execute("SELECT * FROM reparaciones WHERE maquina = %s", (maquina,))
            result = cursor.fetchone()
            
            if result:
                return User(
                    id=result['id'],
                    maquina=result['maquina'],
                    error=result['error'],
                    tecnico=result['tecnico'],
                    created_at=datetime.now()
                )
            return None
        finally:
            cursor.close()
            conn.close()
    
    def find_all(self) -> List[User]:
        """Obtener todas las órdenes de reparación"""
        conn = self._get_connection()
        cursor = conn.cursor(dictionary=True)
        
        try:
            cursor.execute("SELECT * FROM reparaciones")
            results = cursor.fetchall()
            
            return [
                User(
                    id=row['id'],
                    maquina=row['maquina'],
                    error=row['error'],
                    tecnico=row['tecnico'],
                    created_at=datetime.now()
                )
                for row in results
            ]
        finally:
            cursor.close()
            conn.close()
