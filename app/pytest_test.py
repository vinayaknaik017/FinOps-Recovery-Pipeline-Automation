import pytest
from app import app

@pytest.fixture
def client():
    app.testing = True
    with app.test_client() as c:
        yield c

def test_health(client):
    rv = client.get("/health")
    assert rv.status_code == 200
    data = rv.get_json()
    assert data.get("status") == "ok"

def test_predict(client):
    rv = client.post("/predict", json={"input":[1,2,3]})
    assert rv.status_code == 200
    j = rv.get_json()
    assert "result" in j
    assert "latency_ms" in j
