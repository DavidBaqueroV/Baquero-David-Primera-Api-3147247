from sqlalchemy import Column, Integer, String, DateTime
from app.database import Base
from datetime import datetime

class Evento(Base):
    __tablename__ = "eventos"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)
    fecha = Column(DateTime, nullable=False)
    lugar = Column(String, nullable=False)
    descripcion = Column(String, nullable=True)
