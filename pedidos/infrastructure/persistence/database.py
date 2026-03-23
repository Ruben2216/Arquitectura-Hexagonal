import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


URL_BD_PEDIDOS = os.getenv(
    "URL_BD_PEDIDOS",
    "postgresql+psycopg://postgres:postgres123@127.0.0.1:5432/pedidos_db",
)

motor_pedidos = create_engine(URL_BD_PEDIDOS, pool_pre_ping=True)
SesionPedidos = sessionmaker(bind=motor_pedidos, autoflush=False, autocommit=False)
BasePedidos = declarative_base()
