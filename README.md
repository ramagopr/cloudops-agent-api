# CloudOps Agent API

A production-style Python API foundation for an Agentic AI CloudOps assistant.

## Current Features

- FastAPI backend
- `/health` endpoint
- `/chat` endpoint
- OpenAI LLM integration
- Environment-based configuration
- Basic automated test

## Planned Features

- RAG over CloudOps runbooks
- LangGraph agent workflow
- Tool calling for diagnostics
- Docker containerisation
- GitHub Actions CI/CD
- Terraform deployment
- Observability with OpenTelemetry

## Local Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload