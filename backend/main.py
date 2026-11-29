
from fastapi import FastAPI

app = FastAPI(
    title="IA Studio",
    description="AI Engine Platform",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "project": "IA Studio",
        "status": "running",
        "message": "AI Studio Backend is ready"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}
