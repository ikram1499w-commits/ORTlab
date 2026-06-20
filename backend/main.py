import os
import json
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from openai import OpenAI

app = FastAPI()

# Разрешаем CORS для запросов из браузера со Flutter
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Вычисляем точный путь к файлу questions.json в текущей папке backend
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
QUESTIONS_PATH = os.path.join(CURRENT_DIR, "questions.json")

# Инициализируем клиент OpenRouter
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="Key here"  # ← Не забудь вставить свой ключ!
)


# Модель для ИИ-запроса
class ChatRequest(BaseModel):
    question: str


# Эндпоинт вопросов (принимает строго GET)
@app.get("/questions")
def get_questions():
    try:
        if not os.path.exists(QUESTIONS_PATH):
            # Если файла нет, создаем базовый набор, чтобы ничего не падало
            base_questions = [
                {"question": "2 + 2 = ?", "answers": ["3", "4", "5", "6"], "correct": "4"},
                {"question": "Какая буква первая в алфавите?", "answers": ["А", "Б", "В", "Г"], "correct": "А"}
            ]
            with open(QUESTIONS_PATH, "w", encoding="utf-8") as f:
                json.dump(base_questions, f, ensure_ascii=False, indent=4)

        with open(QUESTIONS_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка чтения вопросов: {str(e)}")


# Эндпоинт ИИ (принимает строго POST)
@app.post("/ai")
def ask_ai(req: ChatRequest):
    if not req.question.strip():
        return {"answer": "Пожалуйста, введите корректный вопрос..."}

    try:
        response = client.chat.completions.create(
            model="meta-llama/llama-3.3-70b-instruct:free",
            messages=[
                {
                    "role": "system",
                    "content": "Ты ИИ-репетитор ОРТ. Давай короткие, понятные ответы на русском языке."
                },
                {"role": "user", "content": req.question}
            ]
        )
        return {"answer": response.choices[0].message.content}
    except Exception as e:
        return {"answer": f"Ошибка ИИ: {str(e)}"}