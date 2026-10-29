---
name: agent-interoperability
description: >-
  Guides the architecture and implementation of standardized agent protocols:
  MCP (Model Context Protocol), A2A (Agent-to-Agent), A2UI v0.9 (Declarative
  Generative UI), UCP (Universal Commerce Protocol), and AP2 (Agent Payments
  Protocol). Use when connecting MCP servers, delegating across remote A2A agents,
  emitting A2UI v0.9 components, or implementing UCP/AP2 commerce flows. Do NOT
  use for isolated offline algorithms with no external tools or UIs.
---

# Agent Tools & Interoperability Playbook (`MCP` / `A2A` / `A2UI` / `UCP` / `AP2`)

## When to Use
- Onboarding, configuring, or debugging **MCP** servers (`stdio` or `SSE`).
- Exposing or consuming remote specialist agents via **A2A** (`Agent Card`, `Agent Executor`, `AgentRegistry`, `x402` microtransactions).
- Building safe, framework-agnostic **Generative UIs with A2UI v0.9** (`a2ui-agent-sdk`, `A2uiSchemaManager`, `A2uiPartConverter`, or Hybrid `{"data", "ui", "ui_available"}` payloads).
- Implementing autonomous discovery/cart orchestration (**UCP**) and cryptographic spend mandates (**AP2**).

## When NOT to Use
- Purely local algorithmic tasks with no tool, agent, UI, or commerce integration.

## Protocol Selection Matrix
| Protocol | Role in the Harness | When to Use |
| :--- | :--- | :--- |
| **MCP** | "USB-C for Tools" (`O(N+M)`) | Deterministic, fire-and-forget tool, DB, or API calls. |
| **A2A** | "Factory Radio" | Delegating unbounded, multi-turn problems to remote specialist agents. |
| **A2UI v0.9** | "Generative Display Window" | Returning interactive, declarative UI layouts from a trusted component catalog. |
| **UCP + AP2** | "Supply Chain & Lockbox" | Discovering merchant catalogs/orders (UCP) + enforcing signed spend limits (AP2). |

## Core Best Practices
1. **MCP Consumption over Creation**:
   - Audit public MCP servers before connecting; never pass production credentials to unverified servers; default to read-only mode on live data; debug transport pipes with **MCP Inspector** rather than blindly tweaking prompts.
2. **Avoid the Agentic GOTO Problem**:
   - Do not wrap unbounded multi-turn collaborator agents inside fire-and-forget MCP tools; use **A2A** so the remote specialist can pause, clarify, and resume statefully.
3. **A2UI v0.9 Safety & Hybrid Output**:
   - Never execute raw LLM-generated JS/HTML when declarative UI suffices. Emit A2UI v0.9 flat adjacency component lists validated via `a2ui-agent-sdk` and return hybrid JSON (`{"data": ..., "ui": ..., "ui_available": true}`).
   - See [a2ui_and_a2a_snippets.md](./references/a2ui_and_a2a_snippets.md) for copy-ready implementation patterns.
