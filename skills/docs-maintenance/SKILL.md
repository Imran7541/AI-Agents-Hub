---
name: docs-maintenance
description: >-
  Synchronizes project documentation (README.md, CHANGELOG.md, docs/ARCHITECTURE.md,
  specs/) and multi-session handover files (notes/PROJECT_STATE.md,
  notes/AGENT_HANDOVER.md) whenever code or milestones change. Use after completing
  a feature, bug fix, or architectural change. Do NOT use before any code or spec
  changes have been planned or made.
---

# Documentation & Multi-Session Handover Maintenance (`docs-maintenance`)

## When to Use
- Immediately after completing a feature, milestone, refactor, or bug fix.
- Preparing a project for multi-session or multi-account handover (`notes/AGENT_HANDOVER.md`).
- Auditing Python docstrings (Google Style) or TypeScript comments (JSDoc) so AI and human readers never hallucinate from stale docs.

## When NOT to Use
- Mid-debugging before a root cause is verified.

## Workflow
1. **Sync Code & API Docstrings**:
   - Ensure modified Python functions use **Google-Style Docstrings** (`Args:`, `Returns:`, `Raises:`) and TypeScript/JS functions use **JSDoc**.
2. **Update Repository Documentation**:
   - If public behavior, CLI flags, or setup steps changed, update `README.md`, `CHANGELOG.md`, and `docs/ARCHITECTURE.md`.
   - Ensure `specs/<feature>.md` reflects any approved design adjustments.
3. **Execute Token-Saving Handover Update**:
   - Update `notes/PROJECT_STATE.md` with completed items (`[x]`) and remaining tasks (`[ ]`).
   - Rewrite `notes/AGENT_HANDOVER.md` as a single, self-contained paragraph stating: (a) what was just finished, (b) current verification status, and (c) the exact next file/task to resume on the next session.
