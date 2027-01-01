
from fastapi import FastAPI
from datetime import datetime, timezone

app = FastAPI(
    title="CloudOps Application",
    description="Automated Cloud Deployment Project",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "CloudOps application is running!",
        "status": "healthy"
    }

@app.get("/health")
def health():
    return {
        "status": "UP",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }
