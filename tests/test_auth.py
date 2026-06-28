from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

def test_signup():
    response = client.post(
        "/signup",
        json={
            "name": "Test User",
            "email": "test@example.com",
            "password": "password123",
        },
    )

    assert response.status_code == 201