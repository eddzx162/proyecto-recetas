from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_get_ingredients():
    response = client.get("/ingredients/")

    assert response.status_code == 200