from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

def test_get_servers_empty():
    response = client.get("servers/")

    assert response.status_code == 200
    assert response.json() == []


def test_create_server():
    payload = {
        "name": "Sever Development",
        "host": "192.168.1.10",
        "description": "Server Ubuntu"
    }

    response = client.post("/servers/", json=payload)

    assert response.status_code == 200

    data = response.json()

    assert data["id"] == 1
    assert data["name"] == payload["name"]
    assert data["host"] == payload["host"]
    assert data["description"] == payload ["description"]


def test_list_servers():
    client.post(
        "/servers/",
        json = {
            "name":"server development",
            "host":"192.168.1.10",
            "description":"Server Ubuntu"
        }
    )
    response = client.get("/servers/")
    assert response.status_code == 200

    data = response.json()
    assert len(data) == 1 
    assert data[0]["name"] == "server development"

