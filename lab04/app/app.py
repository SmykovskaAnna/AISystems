from openai import OpenAI, APIConnectionError, APIStatusError

MODEL = "translategemma:4b"

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
    timeout=120.0,
)


def translate(text: str) -> str:
    """Translate one English text into Ukrainian using the local Ollama model."""
    prompt = f"""You are a professional English (en) to Ukrainian (uk) translator. Your goal is to accurately convey the meaning and nuances of the original English text while adhering to Ukrainian grammar, vocabulary, and cultural sensitivities. Produce only the Ukrainian translation, without any additional explanations or commentary.

Please translate the following English text into Ukrainian:


{text}"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        temperature=0,
        max_tokens=200,
    )
    return (response.choices[0].message.content or "").strip()


def main() -> None:
    print("Перекладач англійської на українську")
    print("Введи 'вихід', щоб завершити роботу.")

    while True:
        text = input("\nТекст англійською: ").strip()

        if text.lower() in {"вихід", "exit", "quit"}:
            print("Роботу завершено.")
            break

        if not text:
            print("Введи текст для перекладу.")
            continue

        print("Перекладаю…")
        try:
            result = translate(text)
            if result:
                print("Переклад:", result)
            else:
                print("Модель повернула порожню відповідь. Спробуй ще раз.")
        except APIConnectionError:
            print("Не вдалося підключитися до Ollama. Перевір, чи запущений сервер.")
        except APIStatusError as error:
            if error.status_code == 404:
                print(f"Модель {MODEL} не знайдена. Завантаж її командою: ollama pull {MODEL}")
            else:
                print(f"Помилка API ({error.status_code}): {error.message}")
        except Exception as error:
            print(f"Не вдалося виконати переклад: {error}")


if __name__ == "__main__":
    main()