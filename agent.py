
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
