import pytest
from fastapi import status

class TestEventBasic:
    def test_event_health_check(self, client):
        response = client.get("/health")
        assert response.status_code == 200
        assert "eventos" in response.json().get("status", "").lower()

    @pytest.mark.event_api
    def test_event_creation(self, client, event_data):
        response = client.post("/eventos/", json=event_data)
        assert response.status_code == status.HTTP_201_CREATED
        assert response.json()["nombre"] == event_data["nombre"]

    def test_event_invalid_date(self, client, event_data):
        event_data["fecha"] = "2020-01-01"
        response = client.post("/eventos/", json=event_data)
        assert response.status_code == 400
