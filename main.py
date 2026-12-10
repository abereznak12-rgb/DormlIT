

import json
from pathlib import Path
from agent import find_answer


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

        if not message:
            print("DormIT: Введите сообщение.")
            continue

        answer = find_answer(message, knowledge_base)
        print("DormIT:", answer)


if __name__ == "__main__":
    main()
