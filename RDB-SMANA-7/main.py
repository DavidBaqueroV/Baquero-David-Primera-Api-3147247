from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(
    title="Hotel Ejecutivo Premium",
    description="API para gestionar huéspedes en el Hotel Ejecutivo Premium",
    version="1.0.0"
)

# Modelo de datos para Huésped
class Huesped(BaseModel):
    id: int
    nombre: str
    documento: str
    habitacion: str
    dias_estadia: int

# Base temporal en memoria
base_huespedes: List[Huesped] = []

@app.get("/")
def raiz():
    return {"mensaje": "Bienvenido al sistema de gestión de huéspedes - Hotel Ejecutivo Premium"}

@app.post("/hotel_huespedes/", response_model=Huesped)
def crear_huesped(huesped: Huesped):
    base_huespedes.append(huesped)
    return huesped

@app.get("/hotel_huespedes/", response_model=List[Huesped])
def listar_huespedes():
    return base_huespedes

@app.get("/hotel_huespedes/{id}", response_model=Huesped)
def obtener_huesped(id: int):
    for h in base_huespedes:
        if h.id == id:
            return h
    return {"error": "Huésped no encontrado"}

@app.put("/hotel_huespedes/{id}", response_model=Huesped)
def actualizar_huesped(id: int, huesped_actualizado: Huesped):
    for i, h in enumerate(base_huespedes):
        if h.id == id:
            base_huespedes[i] = huesped_actualizado
            return huesped_actualizado
    return {"error": "Huésped no encontrado"}

@app.delete("/hotel_huespedes/{id}")
def eliminar_huesped(id: int):
    for i, h in enumerate(base_huespedes):
        if h.id == id:
            base_huespedes.pop(i)
            return {"mensaje": f"Huésped con id {id} eliminado"}
    return {"error": "Huésped no encontrado"}
