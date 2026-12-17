import os



def ask_ai(message):
    if not os.getenv("OPENAI_API_KEY"):
        raise RuntimeError("API-ключ не настроен")
    from openai import OpenAI
    client = OpenAI(timeout=15.0, max_retries=0)

    response = client.responses.create(
        model="gpt-6.1-terra",
        instructions=(
            "Ты DormIT, помощник технической поддержки "
            "студенческого общежития. "
            "Отвечай на русском языке, кратко и понятно. "
            "Помогай с вопросами интернета, Wi-Fi, "
            "электричества и технических неисправностей. "
            "Не придумывай правила общежития, "
            "телефоны сотрудников и сроки ремонта. "
            "Не обещай, что заявка уже выполнена. "
            "Не раскрывай персональные данные. "
            "Не давай опасных инструкций по ремонту "
            "электропроводки. "
            "При опасности рекомендуй обратиться "
            "к дежурному или специалисту."
        ),
        input=message,
        max_output_tokens=350,
    )

    answer = response.output_text.strip()

    if not answer:
        raise RuntimeError("ИИ не вернул ответ")

    return answer
