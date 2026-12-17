from ai_client import ask_ai
from report import show_report, export_csv
from logger import log_event
import json
from pathlib import Path

from agent import (
    find_answer,
    classify_message,
    check_escalation,
    check_prohibited,
    ai_fallback_response,
)
from requests import create_request


def load_knowledge_base():
    file_path = Path(__file__).parent / "knowledge_base.json"

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def main():
    knowledge_base = load_knowledge_base()

    print("Добро пожаловать в DormIT!")
    print("Я бот IT-поддержки общежития.")
    print("Готов вам помочь!")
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

        prohibited_reply = check_prohibited(message)
        if prohibited_reply:
            print("DormIT:", prohibited_reply)
            log_event("Запрет", "Отказал")
            continue

        try:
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
                try:
                    ai_answer = ask_ai(message)

                    print("DormIT (ИИ):", ai_answer)
                    log_event("ИИ", "Ответ нейросети")

                except Exception:
                    fallback_reply = ai_fallback_response(message)

                    print("DormIT:", fallback_reply)
                    log_event("Резервный режим", "Резервный ответ")

        except Exception as err:
            fallback_reply = ai_fallback_response(message, error=err)
            print("DormIT:", fallback_reply)

            log_event("Резервный режим", "Аварийный fallback")


if __name__ == "__main__":
    main()
