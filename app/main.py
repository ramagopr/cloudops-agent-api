from fastapi import FastAPI
from pydantic import BaseModel, Field

from app.config import settings
from app.llm_service import ask_llm


app = FastAPI(title=settings.app_name)


class ChatRequest(BaseModel):
    question: str = Field(
        min_length=3,
        description="Question to ask the CloudOps Agent",
    )


class ChatResponse(BaseModel):
    answer: str


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "app": settings.app_name}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    answer = ask_llm(request.question)
    return ChatResponse(answer=answer)