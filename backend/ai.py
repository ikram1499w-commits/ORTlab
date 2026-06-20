from openai import OpenAI

# Подключаемся к бесплатному шлюзу OpenRouter
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="Key here"
)


def ask_ai(text):
    response = client.chat.completions.create(
        model="meta-llama/llama-3.3-70b-instruct:free",

        messages=[
            {
                "role": "system",
                "content": (
                    "Ты ИИ-репетитор ОРТ. "
                    "Объясняй темы школьникам Kyrgyzstan. "
                    "Отвечай понятно и доступно на русском языке."
                )
            },
            {
                "role": "user",
                "content": text
            }
        ]
    )

    return response.choices[0].message.content