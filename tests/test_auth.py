from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_register_user():

    response = client.post(
        "/auth/register",
        json={
            "username": "testuser",
            "email": "test@test.com",
            "password": "123456"
        }
    )

    assert response.status_code in [200, 400]


def test_login_invalid_user():

    response = client.post(
        "/auth/login",
        json={
            "email": "noexiste@test.com",
            "password": "123456"
        }
    )

    assert response.status_code == 401