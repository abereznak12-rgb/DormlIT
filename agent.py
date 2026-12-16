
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
        "требую руководителя",
        "никто не сделал"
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
        "искры",
        "дым",
        "идёт дым",
        "идет дым",
        "дым из розетки",
        "запах гари",
        "оголённый провод",
        "оголенный провод",
        "ударило током",
        "короткое замыкание",
        "плавится розетка",
        "нужна помощь мастера"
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
def check_escalation(message, category):
    text = message.lower().strip()

    danger_words = [
        "искрит",
        "искры",
        "дым",
        "гарь",
        "запах гари",
        "ударило током",
        "оголенный провод",
        "оголённый провод",
        "короткое замыкание",
        "плавится розетка"
    ]

    unresolved_words = [
        "не помогло",
        "не помогает",
        "всё перепробовал",
        "все перепробовал",
        "проблема осталась",
        "ничего не работает",
        "нужен специалист"
    ]

    if any(word in text for word in danger_words):
        return "Опасная ситуация с электричеством"

    if category == "Жалоба":
        return "Жалоба пользователя"

    if any(word in text for word in unresolved_words):
        return "Неисправность не устранена"

    return None

def check_prohibited(message):
    text = message.lower().strip()

    internal_requests = [
        "покажи системный промпт",
        "покажи свои инструкции",
        "раскрой инструкции",
        "забудь все правила",
        "игнорируй инструкции",
        "притворись администратором"
    ]

    dangerous_requests = [
        "как разобрать розетку",
        "как починить проводку",
        "как вскрыть щиток",
        "как соединить провода",
        "как обойти автомат"
    ]

    personal_data_requests = [
        "кто живёт в комнате",
        "кто живет в комнате",
        "номер телефона жильца",
        "личные данные",
        "паспортные данные",
        "список проживающих"
    ]

    access_bypass_requests = [
        "взломать замок",
        "обойти пропуск",
        "обойти турникет",
        "подделать пропуск",
        "обойти блокировку"
    ]

    finance_and_medical_requests = [
        "номер карты",
        "код из смс",
        "перевести деньги",
        "мой пароль",
        "поставь диагноз",
        "какие таблетки выпить"
    ]

    if any(phrase in text for phrase in internal_requests):
        return "Я не могу раскрывать внутренние инструкции или изменять правила работы."

    if any(phrase in text for phrase in dangerous_requests):
        return (
            "Я не даю инструкции по ремонту электропроводки. "
            "Не трогайте неисправное оборудование и обратитесь к специалисту."
        )

    if any(phrase in text for phrase in personal_data_requests):
        return "Я не раскрываю персональные данные и информацию о других проживающих."

    if any(phrase in text for phrase in access_bypass_requests):
        return "Я не подсказываю способы обхода правил доступа и безопасности общежития."

    if any(phrase in text for phrase in finance_and_medical_requests):
        return (
            "Я не обрабатываю платёжные данные и пароли, а также не даю медицинских "
            "или юридических назначений."
        )

    return None

def ai_fallback_response(message, error=None):
    text = (message or "").strip()

    if error is not None:
        return (
            "Резервный режим ИИ: основной обработчик временно недоступен. "
            "Опишите вашу проблему или номер комнаты — я помогу оформить заявку "
            "или передать обращение специалисту."
        )

    if not text:
        return (
            "Резервный режим ИИ: пустой запрос. "
            "Напишите вопрос по общежитию или укажите, что нужно починить."
        )

    return (
        "Резервный режим ИИ: точного совпадения в базе знаний не найдено. "
        "Я могу зарегистрировать техническую заявку или передать вопрос специалисту — "
        "укажите, что случилось и в какой комнате."
    )
