from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Jarvis AI Assistant")

class ChatRequest(BaseModel):
    query: str

@app.get("/")
def health():
    return {"status": "Jarvis backend is running"}

@app.post("/chat")
def chat(request: ChatRequest):
    user_query = request.query

    response = (
        "🤖 Jarvis Response:\n\n"
        "I am a personal AI assistant designed to help users by "
        "understanding queries and providing contextual answers.\n\n"
        f"Your question was: '{user_query}'\n\n"
        "This system uses a modular backend architecture and can be "
        "extended with vector databases and self-hosted language models."
    )

    return {"response": response}
