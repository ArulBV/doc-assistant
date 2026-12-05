# doc-assistant

An AI-powered assistant that answers questions about Markdown documents, with citations.

> Work in progress. Built day by day as a learning project (Dec 2026). Uses only public or synthetic documents.

## Planned architecture

```
React (SSE chat) ──► FastAPI ──► LangGraph agent ──┬─► retrieval tool ──► Qdrant (dense + BM25 hybrid)
                       │            (checkpoints,   └─► MCP tool (FastMCP server)
                       │             approval step)
                       └─► PostgreSQL (threads, checkpoints)
Docker Compose for local runs · Kubernetes manifests for deployment
```

## Progress

- [ ] Day 1–2: Python core package (Markdown parsing, ID extraction, async ingestion), tests
- [ ] Day 3: FastAPI API, validation, middleware, SSE streaming
- [ ] Day 4: LLM calls, structured output, hand-written tool-calling loop
- [ ] Day 5: Qdrant RAG: header-aware chunking, metadata, hybrid search, abstain
- [ ] Day 6: LangChain agent with retrieval tool
- [ ] Day 7: LangGraph: checkpoints, human-in-the-loop approval
- [ ] Day 8: MCP server (FastMCP) connected to the agent
- [ ] Day 9: Docker Compose, Kubernetes manifests, CI pipeline
- [ ] Day 10: React frontend, integration, architecture diagram, demo

## Run

```bash
uv sync
uv run pytest
```
