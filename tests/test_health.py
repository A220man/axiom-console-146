import pytest
from fastapi.testclient import TestClient
from app.main import app


def test_health_endpoint():
    """Test that the health endpoint returns 200 with expected content."""
    client = TestClient(app)
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["service"] == "axiom-console-146"


def test_root_endpoint():
    """Test that the root endpoint returns service info."""
    client = TestClient(app)
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "running"
    assert data["service"] == "axiom-console-146"
