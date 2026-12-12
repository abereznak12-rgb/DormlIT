import json
from pathlib import Path
from datetime import datetime

LOG_FILE = Path(__file__).parent / "events.json"


def log_event(category, action):
    if LOG_FILE.exists():
        with open(LOG_FILE, "r", encoding="utf-8") as file:
            events = json.load(file)
    else:
        events = []

    event = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "category": category,
        "action": action
    }

    events.append(event)

    with open(LOG_FILE, "w", encoding="utf-8") as file:
        json.dump(events, file, ensure_ascii=False, indent=4)
