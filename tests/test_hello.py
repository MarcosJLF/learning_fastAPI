from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_hello_returns_200():
    response = client.get("/")
    assert response.status_code == 200

def test_hello_returns_correct_message():
    response = client.get("/")
    assert response.json() == {"message": "Hello World"}

def test_hello_method_not_allowed():
    response = client.post("/")
    assert response.status_code == 405

# pytest tests/ -v
# PYTHONPATH=. pytest tests/ -v