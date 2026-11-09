---
name: onyx
description: "Onyx Enterprise AI Knowledge Engine & RAG Search. Manage documents, perform semantic search, query indexed codebases, and orchestrate NVIDIA NIM and Gemini LLMs."
version: 1.0.0
---

# Onyx Enterprise AI & RAG Engine

Onyx (formerly Danswer) is an open-source, enterprise-grade AI knowledge search and RAG engine running full-stack on your local environment.

## Deployment Details

- **Web Dashboard**: [http://localhost:3050](http://localhost:3050)
- **Proxy Port**: [http://localhost:8090](http://localhost:8090)
- **Admin Email**: `imranrband100@gmail.com` (Superuser / Admin)
- **Docker Compose Path**: `/home/emran/Documents/AI-Agents-Hub/onyx/deployment/docker_compose`
- **Configured LLM Providers**:
  - **NVIDIA NIM** (Default): `nvidia/nemotron-3.5-bolt-e4b`, `mistralai/mistral-large-4-1t-a52b`, `deepseek-ai/deepseek-v4.1-flash`, `minimaxai/minimax-m3.1-flash`
  - **Google Gemini** (Backup): `gemini-3-flash-preview`, `gemini-3.8-flash`

## Key Capabilities

1. **Document Ingestion & Indexing**:
   - Ingest PDFs, Markdown files, Word documents, codebases, or raw text.
   - Built-in OpenSearch and MinIO storage index chunks for dense semantic and hybrid keyword search.

2. **Autonomous RAG Chat**:
   - Chat with private documents via web interface or API.
   - Exact citation references with direct source chunk links.

3. **Multi-Connector Support**:
   - Connect GitHub repositories, Google Drive, Confluence, Slack, Notion, or local folders.

## Managing Onyx Stack

### Check Health & Running Containers
```bash
docker ps --filter "name=onyx" --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}"
```

### Stop Onyx
```bash
cd /home/emran/Documents/AI-Agents-Hub/onyx/deployment/docker_compose
docker compose stop
```

### Start Onyx
```bash
cd /home/emran/Documents/AI-Agents-Hub/onyx/deployment/docker_compose
docker compose up -d
```

### Programmatic Query Test (Inside Container)
```bash
docker exec -i onyx-api_server-1 python3 -c "
from onyx.db.engine.sql_engine import SqlEngine, get_session_with_current_tenant
from onyx.llm.factory import get_default_llm
from onyx.llm.models import GenerationRequest, UserMessage

SqlEngine.init_engine(pool_size=5, max_overflow=10)
with get_session_with_current_tenant() as db_session:
    llm = get_default_llm()
    res = llm.invoke(GenerationRequest(messages=[UserMessage(content='Hello')]))
    print(res)
"
```
