from fastapi.testclient import TestClient

from app.main import app


def test_add_and_list():
    client = TestClient(app)
    client.post("/items", json={"name": "rice"})
    assert client.get("/items").json()[0]["name"] == "rice"
