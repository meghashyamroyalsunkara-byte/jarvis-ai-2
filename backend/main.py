
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .persistence import (
    load_data,
    get_assistant_status,
    update_settings
)

app = FastAPI(
    title="JARVIS AI 2.1",
    version="2.1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET", "POST", "PUT"],
    allow_headers=["*"]
)

@app.get("/")
def home():
    return {
        "message": "JARVIS AI 2.1 Backend",
        "status": "online"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/assistant")
def assistant():
    return get_assistant_status()

@app.get("/data")
def get_all_data():
    return load_data()

@app.get("/settings")
def get_settings():
    return load_data()["settings"]

@app.put("/settings")
def save_settings(settings: dict):
    return update_settings(settings)
