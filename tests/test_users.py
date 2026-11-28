from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "User Management System API is running"


def test_create_user():
    response = client.post(
        "/users",
        json={"name": "Test User", "email": "testuser123@example.com"}
    )
    assert response.status_code in [200, 400]


def test_get_users():
    response = client.get("/users")
    assert response.status_code == 200
    assert isinstance(response.json(), list)