from datetime import datetime
from pydantic import BaseModel
from typing import Optional


class User(BaseModel):
    """Entidad de dominio: Orden de reparación"""
    id: int
    maquina: str
    error: str
    tecnico: str
    created_at: datetime


class UserCreate(BaseModel):
    """Modelo para crear una orden de reparación"""
    maquina: str
    error: str
    tecnico: str
