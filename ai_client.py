import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

cert_path = BASE_DIR / "russian_trusted_root_ca_pem.crt"

if cert_path.exists():
    os.environ["GIGACHAT_CA_BUNDLE_FILE"] = str(cert_path)


def ask_ai(message):
    credentials = os.getenv("GIGACHAT_CREDENTIALS")

    if not credentials:
        raise RuntimeError("Ключ GigaChat не настроен")

    from gigachat import GigaChat

    instructions = (
        "Ты DormIT, помощник технической поддержки общежития. "
        "Отвечай кратко и понятно на русском языке. "
        "Помогай с проблемами интернета, Wi-Fi и оборудования. "
        "Не придумывай контакты сотрудников и правила общежития. "
        "Не давай опасных инструкций по ремонту электрики. "
        "Если ситуация опасная, рекомендуй обратиться к специалисту."
    )

    with GigaChat(
        credentials=credentials,
        scope="GIGACHAT_API_PERS",
        model="GigaChat-2",
        base_url="https://api.giga.chat/v1",
        timeout=15.0,
    ) as client:

        response = client.chat.create(
            instructions + "\n\nВопрос студента: " + message
        )

        answer = response.messages[0].content[0].text

        if not answer:
            raise RuntimeError("GigaChat не вернул ответ")

        return answer.strip()
