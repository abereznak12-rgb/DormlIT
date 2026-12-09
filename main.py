
import json
from pathlib import Path


def load_knowledge_base():
    file_path = Path(__file__).parent / "knowledge_base.json"

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def find_answer(message, knowledge_base):
    message = message.lower()
    best_answer = None
    best_score = 0

    for item in knowledge_base:
        score = 0

        for keyword in item["keywords"]:
            if keyword.lower() in message:
                score += 1

        if score > best_score:
            best_score = score
            best_answer = item["answer"]

    if best_score >= 2:
        return best_answer

    return "Я пока не знаю ответа на этот вопрос. Обратитесь к специалисту."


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

        if not message:
            print("DormIT: Введите сообщение.")
            continue

        answer = find_answer(message, knowledge_base)
        print("DormIT:", answer)


if __name__ == "__main__":
    main()
