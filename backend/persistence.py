
import json
import os
import tempfile
from pathlib import Path
from threading import RLock

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "persistence.json"

_lock = RLock()

DEFAULT_DATA = {
    "version": "2.1.0",
    "assistant": {
        "name": "JARVIS",
        "wakeWord": "Hey JARVIS",
        "status": "initializing"
    },
    "owner": {
        "id": "owner",
        "authentication": "pending"
    },
    "users": [],
    "conversations": [],
    "devices": [],
    "settings": {
        "theme": "blue-hud",
        "voice": "deep",
        "memoryEnabled": True
    }
}


def load_data():
    with _lock:
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

        if not DATA_FILE.exists():
            save_data(DEFAULT_DATA)

        with DATA_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)


def save_data(data):
    with _lock:
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

        fd, temp_path = tempfile.mkstemp(
            dir=str(DATA_FILE.parent),
            prefix="jarvis_",
            suffix=".tmp"
        )

        try:
            with os.fdopen(fd, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=2)
                file.flush()
                os.fsync(file.fileno())

            os.replace(temp_path, DATA_FILE)
        finally:
            if os.path.exists(temp_path):
                os.unlink(temp_path)


def get_assistant_status():
    data = load_data()
    return data["assistant"]


def update_settings(settings):
    data = load_data()
    data["settings"].update(settings)
    save_data(data)
    return data["settings"]
