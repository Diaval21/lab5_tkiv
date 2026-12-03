from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_get_existed_user():
    response = client.get("/users/1")

    assert response.status_code == 200
    assert response.json() == {"id": 1, "name": "Sam"}


def test_get_nonexistent_user():
    response = client.get("/users/999")

    assert response.status_code == 404


def test_get_users():
    response = client.get("/users")

    assert response.status_code == 200
    assert response.json() == [
        {"id": 1, "name": "Sam"},
        {"id": 2, "name": "Dean"}
    ]


def test_create_user():
    response = client.post("/users?user_id=3&name=Castiel")

    assert response.status_code == 201
    assert response.json() == {"id": 3, "name": "Castiel"}


def test_create_existing_user():
    response = client.post("/users?user_id=1&name=Sam")

    assert response.status_code == 409