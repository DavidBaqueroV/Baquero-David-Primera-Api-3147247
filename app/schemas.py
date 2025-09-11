from pydantic import BaseModel, Field
from datetime import datetime

class EventoBase(BaseModel):
    nombre: str = Field(..., min_length=3)
    fecha: datetime
    lugar: str
    descripcion: str | None = None

class EventoCreate(EventoBase):
    pass

class EventoResponse(EventoBase):
    id: int

    class Config:
        orm_mode = True
