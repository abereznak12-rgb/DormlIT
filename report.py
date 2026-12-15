import csv
import json
from pathlib import Path
from collections import Counter

LOG_FILE = Path(__file__).parent / "events.json"


def show_report():
    if not LOG_FILE.exists():
        print("DormIT: Журнал событий пока пуст.")
        return

    with open(LOG_FILE, "r", encoding="utf-8") as file:
        events = json.load(file)

    categories = Counter(event["category"] for event in events)

    transferred = sum(
        1 for event in events
        if event["action"] == "Передано специалисту"
    )

    print("\n===== Отчёт DormIT =====")
    print("Всего обращений:", len(events))
    print("Вопросы:", categories["Вопрос"])
    print("Заявки:", categories["Заявка"])
    print("Жалобы:", categories["Жалоба"])
    print("Неизвестные:", categories["Неизвестно"])
    print("Передано специалисту:", transferred)
    print("========================")
def export_csv():
    if not LOG_FILE.exists():
        print("DormIT: Нет данных для экспорта.")
        return

    with open(LOG_FILE, "r", encoding="utf-8") as file:
        events = json.load(file)

    if not events:
        print("DormIT: Журнал событий пуст.")
        return

    csv_file = Path(__file__).parent / "events.csv"

    with open(csv_file, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["timestamp", "category", "action", "prev_hash", "hash"],
            extrasaction="ignore",

        )

        writer.writeheader()
        writer.writerows(events)

    print("DormIT: Журнал экспортирован в events.csv")
