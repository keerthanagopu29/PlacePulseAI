import sys
from pathlib import Path

from fastapi.testclient import TestClient

# Add the backend directory to Python's import path
BACKEND_DIR = Path(__file__).resolve().parent.parent / "backend"
sys.path.insert(0, str(BACKEND_DIR))

from main import app  # noqa: E402

client = TestClient(app)


def test_homepage():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["project"] == "PlacePulse AI"
    assert response.json()["status"] == "running"


def test_health_check():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"
    assert response.json()["application"] == "PlacePulse AI"


def test_api_documentation():
    response = client.get("/docs")

    assert response.status_code == 200