
def main():
    print("Добро пожаловать в DormIT!")
    print("Я бот IT-поддержки общежития.")
    print("Напишите /exit, чтобы завершить работу.")

    while True:
        message = input("\nВы: ").strip()

        if message == "/exit":
            print("DormIT: До свидания!")
            break

        if not message:
            print("DormIT: Пожалуйста, введите сообщение.")
            continue

        print("DormIT: Ваше сообщение получено.")


if __name__ == "__main__":
    main()
