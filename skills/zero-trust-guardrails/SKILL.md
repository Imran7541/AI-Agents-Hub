---
name: zero-trust-guardrails
description: >-
  Implements Zero-Trust Agentic Security Guardrails including Dynamic ContextResolver
  ([[VARIABLE_NAME]] PII masking), Hybrid Policy Server (Structural YAML + Semantic
  LLM gating), and SQLite MCP Knowledge Base servers. Use when adding security
  middleware, sanitizing prompts/tool arguments, enforcing role/environment tool
  blocks, or exposing a local knowledge base via MCP. Do NOT use for UI styling.
---

# Zero-Trust Development & Safety Harness (`zero-trust-guardrails`)

## When to Use
- Protecting an agent pipeline against **Context Hallucination** and PII leakage using `[[VARIABLE_NAME]]` placeholders.
- Intercepting tool calls with a **Hybrid Policy Server** (Structural YAML Traffic Lights + Semantic LLM Referee).
- Spinning up a lightweight **MCP Server** (`mcp_sqlite_server.py`) for structured knowledge retrieval.

## When NOT to Use
- Static frontend layout design or CSS styling.

## Bundled Production Modules (`scripts/`)
1. **Dynamic ContextResolver & Tool Argument Sanitizer**:
   - File: [context_resolver.py](./scripts/context_resolver.py)
   - Replaces `[[VARIABLE_NAME]]` placeholders from `override_state` or `os.environ` at tool-execution time so sensitive emails, URLs, and IDs are never hardcoded in prompts or test suites.
2. **Hybrid Policy Server (Structural + Semantic Gating)**:
   - File: [policy_server.py](./scripts/policy_server.py) + [policies.yaml](./assets/policies.yaml)
   - Enforces deterministic environment/role blocks first, then invokes Gemini semantic evaluation to prevent unmasked PII leaks.
3. **SQLite Knowledge Base MCP Server & Client**:
   - Files: [mcp_sqlite_server.py](./scripts/mcp_sqlite_server.py) and [mcp_client_example.py](./scripts/mcp_client_example.py)
   - Exposes `query_knowledge` (`SELECT`-only guard) and `add_knowledge` over standard MCP `stdio`.
