from report import show_report, export_csv
from logger import log_event
import json
from pathlib import Path

from agent import find_answer, classify_message, check_escalation, check_prohibited
from requests import create_request


def load_knowledge_base():
    file_path = Path(__file__).parent / "knowledge_base.json"

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def main():
    knowledge_base = load_knowledge_base()

    print("Добро пожаловать в DormIT!")
    print("Я бот IT-поддержки общежития.")
    print("Введите /exit для выхода.")

    while True:
        message = input("\nВы: ").strip()

        if message.lower() == "/exit":
            print("DormIT: До свидания!")
            break
        if message.lower() == "/report":
            show_report()
            continue
        if message.lower() == "/export":
            export_csv()
            continue

        if not message:
            print("DormIT: Введите сообщение.")
            continue
        prohibited_answer = check_prohibited(message)

        if prohibited_answer:
            print("DormIT:", prohibited_answer)
            log_event("Неизвестно", "Отказал")
            continue
        category = classify_message(message, knowledge_base)
        reason = check_escalation(message, category)

        print("Категория:", category)

        if reason:
            request_id = create_request(message, category, reason)

            if reason == "Опасная ситуация с электричеством":
                print("DormIT: Внимание! Возможна опасность.")
                print("DormIT: Не трогайте неисправное оборудование.")
                print("DormIT: Отойдите от опасного участка и сообщите дежурному.")

            print("DormIT: Обращение передано специалисту.")
            print("Номер обращения:", request_id)

            log_event(category, "Передано специалисту")

        elif category == "Вопрос":
            answer = find_answer(message, knowledge_base)
            print("DormIT:", answer)

            log_event(category, "Ответил")

        elif category == "Заявка":
            request_id = create_request(
                message,
                category,
                "Стандартная техническая заявка"
            )

            print("DormIT: Заявка зарегистрирована.")
            print("Номер заявки:", request_id)

            log_event(category, "Заявка зарегистрирована")

        else:
            print("DormIT: Я помогаю только с техническими вопросами общежития.")

            log_event(category, "Отказал")


if __name__ == "__main__":
    main()
