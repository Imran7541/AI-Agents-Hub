---
name: spec-driven-blueprint
description: >-
  Scaffolds new projects and generates production-grade technical specifications
  using Spec-Driven Development (SDD), Hybrid Markdown + Conditional YAML, Gherkin
  BDD scenarios, and the Mandatory Directory Architecture. Use when starting a new
  project, writing a feature spec in specs/, or structuring an existing repository.
  Do NOT use for isolated one-line bug fixes or reading external documentation.
---

# Spec-Driven Development (SDD) & Project Architect Skill

## When to Use
- Initializing a new project or repository from scratch ("The Architect" mode).
- Designing a new feature or microservice before writing implementation code.
- Converting vague user requirements ("vibes") into a deterministic `specs/<feature>.md` blueprint.

## When NOT to Use
- Fixing an isolated bug with a known stack trace (use Forensic Specialist workflow).
- Running routine code reviews on existing PRs (use `code-check`).

## Workflow
1. **No YOLO Mode (Confirm Architecture First)**:
   - Clarify any ambiguous requirements before generating application code.
   - Propose the folder layout, tech stack, and **exact library version numbers** for user confirmation.
   - **Auto-Reverse Engineering Hook**: If creating a website, web application, or mobile/desktop app requires understanding, replicating, or extracting a feature/flow/API from an existing reference website, JS bundle, HAR capture, Android APK, Electron app, or binary, **automatically activate the `reverse-engineer-anything` skill** (`~/.gemini/config/skills/reverse-engineer-anything/SKILL.md`) first to gather Evidence before drafting `specs/<feature>.md`.
2. **Scaffold Mandatory Directory Structure**:
   - Run the bundled scaffolding script to create `.env.example`, `.gitignore`, `specs/`, `docs/ARCHITECTURE.md`, `notes/PROJECT_STATE.md`, `notes/AGENT_HANDOVER.md`, `config/policies.yaml`, `src/`, and `tests/`:
     ```bash
     python3 ~/.gemini/config/skills/spec-driven-blueprint/scripts/scaffold_project.py /path/to/project --name "project-name"
     ```
3. **Draft the Specification (`specs/<feature>.md`)**:
   - Copy or adapt [spec_template.md](./assets/spec_template.md).
   - Use **Markdown headers** for narrative context, architectural "Why", and Mermaid diagrams.
   - Switch to **flat/structured YAML** for configurations, database schemas, or API contracts with nesting depth > 3 (maximizes Gemini parsing accuracy and prevents JSON format tax).
   - Define **Gherkin BDD Scenarios** (`Scenario` / `Given` / `When` / `Then`) covering happy paths, error states, and edge cases.
4. **Update Handover State**:
   - Record the approved blueprint in `notes/PROJECT_STATE.md` and `notes/AGENT_HANDOVER.md`.
