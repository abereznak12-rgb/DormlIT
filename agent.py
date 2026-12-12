
def find_answer(message, knowledge_base):
    message = message.lower().strip()

    best_answer = None
    best_score = 0

    for item in knowledge_base:
        score = 0

        for keyword in item["keywords"]:
            keyword = keyword.lower()

            if keyword in message:
                score += len(keyword)

        if score > best_score:
            best_score = score
            best_answer = item["answer"]

    if best_score > 0:
        return best_answer

    return "Я пока не знаю ответа на этот вопрос. Обратитесь к специалисту."
def classify_message(message, knowledge_base):
    text = message.lower().strip()

    if not text:
        return "Неизвестно"

    complaint_words = [
        "жалоба",
        "жалуюсь",
        "никто не чинит",
        "никто не пришёл",
        "никто не пришел",
        "уже три дня",
        "сколько можно",
        "когда почините",
        "когда включат",
        "требую руководителя"
    ]

    request_words = [
        "создай заявку",
        "оставить заявку",
        "подать заявку",
        "нужен мастер",
        "вызвать мастера",
        "нужен техник",
        "сломалась розетка",
        "не работает розетка",
        "искрит",
        "дым из розетки",
        "запах гари"
    ]

    for word in complaint_words:
        if word in text:
            return "Жалоба"

    for word in request_words:
        if word in text:
            return "Заявка"

    answer = find_answer(message, knowledge_base)

    if answer != "Я пока не знаю ответа на этот вопрос. Обратитесь к специалисту.":
        return "Вопрос"

    return "Неизвестно"

    best_answer = None
    best_score = 0

    for item in knowledge_base:
        score = 0

        for keyword in item["keywords"]:
            keyword = keyword.lower()

            if keyword in message:
                score += len(keyword)

        if score > best_score:
            best_score = score
            best_answer = item["answer"]

    if best_score > 0:
        return best_answer

    return "Я пока не знаю ответа на этот вопрос. Обратитесь к специалисту."
