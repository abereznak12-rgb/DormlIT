import json
from pathlib import Path
from datetime import datetime

REQUESTS_FILE = Path(__file__).parent / "requests.json"


def create_request(message, category, reason):
    if REQUESTS_FILE.exists():
        with open(REQUESTS_FILE, "r", encoding="utf-8") as file:
            requests = json.load(file)
    else:
        requests = []

    request_id = len(requests) + 1

    request = {
        "id": request_id,
        "time": datetime.now().isoformat(timespec="seconds"),
        "category": category,
        "message": message,
        "reason": reason,
        "status": "Передано специалисту"
    }

    requests.append(request)

    with open(REQUESTS_FILE, "w", encoding="utf-8") as file:
        json.dump(requests, file, ensure_ascii=False, indent=4)

    return request_id
