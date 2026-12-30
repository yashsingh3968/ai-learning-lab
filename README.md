# ai-learning-lab
https://ai-learn-python.netlify.app
My practice project for Python, RAG, MCP and Docker
# AI Learning Lab

My practice project for learning Python, Git, LLMs with Ollama, RAG, MCP and Docker.

## What's inside

| File | What it does |
|------|--------------|
| `python_basics/` | Six small Python lessons |
| `ollama_chat.py` | Chat with a local LLM (qwen2.5:1.5b) |
| `ollama_embed.py` | Turn text into embeddings and compare meanings |
| `data/` | Sample documents for a fictional cafe |
| `rag.py` | Retrieval-Augmented Generation from scratch |
| `mcp_server.py` | An MCP server with tools, a resource and a prompt |
| `mcp_client.py` | An MCP client that calls the server |
| `mcp_agent.py` | An AI agent: Ollama + MCP tools |
| `app.py` | A FastAPI web API for the RAG assistant |
| `Dockerfile`, `docker-compose.yml` | Run the API in Docker |

## Quick start

```bash
ollama pull qwen2.5:1.5b
ollama pull nomic-embed-text
python -m venv .venv
# Windows: .venv\Scripts\activate     Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
python rag.py
```

## Run with Docker

```bash
docker compose up --build
```

Then open http://localhost:8000/docs
