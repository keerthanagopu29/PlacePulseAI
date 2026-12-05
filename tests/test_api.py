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
def trigger_test_error():
    raise RuntimeError("This is a controlled test exception")


app.add_api_route("/test-error", trigger_test_error, methods=["GET"])


def test_global_exception_handler():
    test_client = TestClient(app, raise_server_exceptions=False)

    response = test_client.get("/test-error")

    assert response.status_code == 500
    assert response.json() == {
        "error": "Internal Server Error",
        "message": "An unexpected error occurred. Please try again later.",
    }
def test_api_version():
    response = client.get("/api/v1/")

    assert response.status_code == 200
    assert response.json() == {
        "application": "PlacePulse AI",
        "api_version": "v1",
        "status": "active",
        "message": "Welcome to the PlacePulse AI version 1 API!",
    }
def test_health_check_details():
    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
    assert data["application"] == "PlacePulse AI"
    assert data["version"] == "0.1.0"
    assert "timestamp" in data
    assert data["checks"]["application"] == "operational"