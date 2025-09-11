from datetime import datetime, timedelta
from fastapi import status

def test_listar_y_obtener_eventos(client):
    # 1. Crear un evento
    data = {
        "nombre": "Meetup FastAPI",
        "fecha": (datetime.now() + timedelta(days=1)).isoformat(),
        "lugar": "Bogotá",
        "descripcion": "Evento de prueba"
    }
    r = client.post("/eventos/", json=data)
    assert r.status_code == status.HTTP_201_CREATED
    evento_creado = r.json()
    event_id = evento_creado["id"]

    # 2. Listar todos los eventos
    r = client.get("/eventos/")
    assert r.status_code == status.HTTP_200_OK
    lista = r.json()
    assert any(e["id"] == event_id for e in lista)  # El evento debe estar en la lista

    # 3. Obtener evento por ID
    r = client.get(f"/eventos/{event_id}")
    assert r.status_code == status.HTTP_200_OK
    evento_obtenido = r.json()
    assert evento_obtenido["id"] == event_id
    assert evento_obtenido["nombre"] == "Meetup FastAPI"
