import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


URL_BD_USUARIOS = os.getenv(
	"URL_BD_USUARIOS",
	"mysql+pymysql://root:1234@127.0.0.1:3306/usuarios_db",
)

motor_usuarios = create_engine(URL_BD_USUARIOS, pool_pre_ping=True)
SesionUsuarios = sessionmaker(bind=motor_usuarios, autoflush=False, autocommit=False)
BaseUsuarios = declarative_base()
