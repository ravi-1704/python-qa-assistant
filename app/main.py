from fastapi import FastAPI
from pydantic import BaseModel

from app.rag import get_answer

app = FastAPI()


class QuestionRequest(BaseModel):
    question: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/ask")
def ask_question(request: QuestionRequest):

    answer = get_answer(request.question)

    return {
        "question": request.question,
        "answer": answer
    }