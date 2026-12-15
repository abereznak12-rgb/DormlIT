import json
from pathlib import Path

from logger import GENESIS_HASH, LOG_FILE, compute_hash


def verify_chain(log_path: Path = LOG_FILE) -> bool:
    if not log_path.exists():
        print("Файл журнала events.json не найден.")
        return False

    with open(log_path, "r", encoding="utf-8") as file:
        events = json.load(file)

    if not events:
        print("Журнал событий пуст — проверять нечего.")
        return True

    expected_prev_hash = GENESIS_HASH

    for index, event in enumerate(events):
        prev_hash = event.get("prev_hash")
        stored_hash = event.get("hash")

        if prev_hash != expected_prev_hash:
            print(f"Ошибка на записи #{index}: нарушен prev_hash.")
            return False

        event_core = {
            "timestamp": event.get("timestamp"),
            "category": event.get("category"),
            "action": event.get("action"),
        }
        recalculated_hash = compute_hash(prev_hash, event_core)

        if recalculated_hash != stored_hash:
            print(f"Ошибка на записи #{index}: хэш не совпадает (данные изменены).")
            return False

        expected_prev_hash = stored_hash

    print(f"Цепочка SHA-256 в порядке. Проверено записей: {len(events)}.")
    return True


if __name__ == "__main__":
    verify_chain()
