from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime
from app import models, schemas
from app.database import get_db

router = APIRouter(prefix="/eventos", tags=["Eventos"])

@router.post("/", response_model=schemas.EventoResponse, status_code=status.HTTP_201_CREATED)
def crear_evento(evento: schemas.EventoCreate, db: Session = Depends(get_db)):
    if evento.fecha < datetime.now():
        raise HTTPException(status_code=400, detail="No se puede crear evento en el pasado")
    nuevo = models.Evento(**evento.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo
from typing import List

@router.get("/", response_model=List[schemas.EventoResponse])
def listar_eventos(db: Session = Depends(get_db)):
    """
    Devuelve una lista con todos los eventos registrados.
    """
    eventos = db.query(models.Evento).all()
    return eventos


@router.get("/{evento_id}", response_model=schemas.EventoResponse)
def obtener_evento(evento_id: int, db: Session = Depends(get_db)):
    evento = db.query(models.Evento).filter(models.Evento.id == evento_id).first()
    if not evento:
        raise HTTPException(status_code=404, detail="Evento no encontrado")
    return evento

@router.put("/{evento_id}", response_model=schemas.EventoResponse)
def actualizar_evento(evento_id: int, datos: schemas.EventoCreate, db: Session = Depends(get_db)):
    evento = db.query(models.Evento).filter(models.Evento.id == evento_id).first()
    if not evento:
        raise HTTPException(status_code=404, detail="Evento no encontrado")
    for k, v in datos.dict().items():
        setattr(evento, k, v)
    db.commit()
    db.refresh(evento)
    return evento

@router.delete("/{evento_id}", status_code=status.HTTP_204_NO_CONTENT)
def eliminar_evento(evento_id: int, db: Session = Depends(get_db)):
    evento = db.query(models.Evento).filter(models.Evento.id == evento_id).first()
    if not evento:
        raise HTTPException(status_code=404, detail="Evento no encontrado")
    db.delete(evento)
    db.commit()
    return
