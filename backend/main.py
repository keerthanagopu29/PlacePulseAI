
from fastapi import FastAPI

app = FastAPI(
    title="PlacePulse AI",
    description="An AI-powered location intelligence platform.",
    version="0.1.0",
)


@app.get("/")
def root():
    return {
        "project": "PlacePulse AI",
        "message": "Welcome to PlacePulse AI!",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "PlacePulse AI",
    }
