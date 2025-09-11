from datetime import datetime, timedelta

def test_event_fecha_pasada(client):
    data = {
        "nombre": "Evento viejo",
        "fecha": (datetime.now() - timedelta(days=5)).isoformat(),
        "lugar": "Bogotá",
        "descripcion": "No debería crearse"
    }
    r = client.post("/eventos/", json=data)
    assert r.status_code == 400

def test_event_not_found(client):
    r = client.get("/eventos/9999")
    assert r.status_code == 404
