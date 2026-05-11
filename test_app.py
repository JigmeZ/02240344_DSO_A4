import pytest
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

# --- Basic sanity test (from assignment) ---
def test_home_math():
    assert 1 + 1 == 2

# --- Route tests ---
def test_home_route(client):
    response = client.get("/")
    assert response.status_code == 200
    data = response.get_json()
    assert data["message"] == "Hello from CI/CD Pipeline!"
    assert data["status"] == "running"

def test_health_route(client):
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "healthy"

def test_add_route(client):
    response = client.get("/add/3/4")
    assert response.status_code == 200
    data = response.get_json()
    assert data["result"] == 7

def test_add_zeros(client):
    response = client.get("/add/0/0")
    assert response.status_code == 200
    assert response.get_json()["result"] == 0
