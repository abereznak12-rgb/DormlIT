import hashlib
import json
from datetime import datetime
from pathlib import Path

LOG_FILE = Path(__file__).parent / "events.json"
GENESIS_HASH = "0" * 64


def compute_hash(prev_hash: str, event_data: dict) -> str:
    payload = json.dumps(event_data, ensure_ascii=False, sort_keys=True)
    raw = f"{prev_hash}|{payload}".encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


def log_event(category, action):
    if LOG_FILE.exists():
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            events = json.load(file)
    else:
        events = []

    prev_hash = events[-1]["hash"] if events and "hash" in events[-1] else GENESIS_HASH

    timestamp = datetime.now().isoformat(timespec="seconds")
    event_core = {
        "timestamp": timestamp,
        "category": category,
        "action": action,
    }

    event = {
        **event_core,
        "prev_hash": prev_hash,
        "hash": compute_hash(prev_hash, event_core),
    }

    events.append(event)

    with open(LOG_FILE, "w", encoding="utf-8") as file:
        json.dump(events, file, ensure_ascii=False, indent=4)