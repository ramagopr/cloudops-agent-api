from openai import OpenAI

from app.config import settings


client = OpenAI(api_key=settings.openai_api_key)


def ask_llm(question: str) -> str:
    """
    Calls the LLM and returns a plain text answer.

    This is intentionally simple on Day 1.
    Later we will replace/extend this with:
    - RAG retrieval
    - LangGraph workflow
    - tool calling
    - tracing
    """

    response = client.responses.create(
        model=settings.openai_model,
        instructions=(
            "You are a senior cloud and DevOps assistant. "
            "Explain issues clearly, practically, and safely. "
            "If the user asks about cloud errors, separate likely cause, "
            "evidence, and next steps."
        ),
        input=question,
    )

    return response.output_text