# app/main.py
from fastapi import FastAPI
from app.database import Base, engine
from app.routers import eventos

# Inicializa la base de datos (crea las tablas si no existen)
Base.metadata.create_all(bind=engine)

# Crea la aplicación FastAPI
app = FastAPI(
    title="API de Eventos - Ficha 3147247",
    description="API para gestión de eventos (CRUD completo).",
    version="1.0.0"
)

# Endpoint de verificación de salud (para saber si la API corre)
@app.get("/health")
def health_check():
    return {"status": "API de eventos funcionando correctamente"}

# Incluimos el router de eventos (¡esto activa tus endpoints!)
app.include_router(eventos.router)
