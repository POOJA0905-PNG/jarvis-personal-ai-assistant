from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI(title="Jarvis AI Assistant")

# -----------------------------
# Request Body Schema
# -----------------------------
class ChatRequest(BaseModel):
    query: str

# -----------------------------
# Health Check
# -----------------------------
@app.get("/")
def health():
    return {"status": "Jarvis backend is running"}

# -----------------------------
# Chat Endpoint (LM Studio)
# -----------------------------
@app.post("/chat")
def chat(request: ChatRequest):
    user_query = request.query

    prompt = (
        "You are Jarvis, a professional personal AI assistant.\n"
        "Answer the user query clearly and concisely.\n\n"
        f"User: {user_query}\n"
        "Assistant:"
    )

    response = requests.post(
        "http://localhost:1234/v1/chat/completions",
        headers={
            "Content-Type": "application/json"
        },
        json={
            "model": "local-model",
            "messages": [
                {"role": "system", "content": "You are Jarvis, a helpful AI assistant."},
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.7,
            "max_tokens": 200
        },
        timeout=60
    )

    result = response.json()
    answer = result["choices"][0]["message"]["content"]

    return {"response": answer}
