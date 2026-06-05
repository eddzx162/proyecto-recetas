from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_get_recipes():
    response = client.get("/recipes/")

    assert response.status_code == 200


def test_get_generated_recipes():
    response = client.get("/recipes/generated")

    assert response.status_code == 200