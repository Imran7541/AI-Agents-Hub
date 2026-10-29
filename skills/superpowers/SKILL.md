---
name: superpowers
description: "Complete software development methodology suite for coding agents (obra/superpowers). Includes structured brainstorming, TDD (test-driven-development), systematic-debugging, writing-plans, executing-plans, subagent-driven-development, code-review, and verification-before-completion. Use when starting new features, designing systems, fixing complex bugs, or when the user invokes /superpowers."
---

# Superpowers Master Suite

Superpowers is a complete software development methodology for coding agents, built on top of a set of composable skills.

## Core Workflow

```
1. User says "Build X" / "Add Y"
   └── Invoke `brainstorming` (clarify intent, design in bite-sized chunks)
2. Spec Approved
   └── Invoke `writing-plans` (TDD, YAGNI, DRY, granular task breakdown)
3. User says "Go"
   └── Invoke `subagent-driven-development` or `executing-plans`
       ├── For each task:
       │   ├── Invoke `test-driven-development` (Failing test first)
       │   ├── Write minimal passing code
       │   └── Verify test passes
       └── Review diff before moving to next task
4. Completion Check
   └── Invoke `verification-before-completion` (Hard evidence required)
5. Branch Merge
   └── Invoke `finishing-a-development-branch`
```

## The 15 Composable Superpowers Skills

| Skill | Purpose |
|---|---|
| **`using-superpowers`** | Enforces that relevant skills are invoked BEFORE taking any unstructured action. |
| **`brainstorming`** | Clarifies project goals, sizes work, explores approaches, and drafts modular specs. |
| **`writing-plans`** | Creates implementation plans so clear that junior agents can execute without deviation. |
| **`executing-plans`** | Methodically executes plans with real-time checklist tracking. |
| **`subagent-driven-development`** | Spawns subagents to work through engineering tasks autonomously for hours. |
| **`test-driven-development`** | Enforces Red-Green-Refactor: failing test first, minimal code, refactor. |
| **`systematic-debugging`** | Forensic root-cause analysis (`Request -> Component -> Error`) instead of guessing. |
| **`verification-before-completion`** | Requires real terminal/test verification output before claiming completion. |
| **`requesting-code-review`** | Formats diffs, risks, and verification results for review. |
| **`receiving-code-review`** | Evaluates code review feedback with technical rigor rather than blind compliance. |
| **`using-git-worktrees`** | Isolates agent work in Git worktrees to prevent working directory conflicts. |
| **`finishing-a-development-branch`** | Finalizes, squashes, tests, and integrates work into the target branch. |
| **`dispatching-parallel-agents`** | Runs 2+ independent tasks across parallel subagents without shared state. |
| **`writing-skills`** | Designs, writes, and verifies new agent skills. |
| **`diagnosing-superpowers`** | Inspects why a superpowers session or skill behaved unexpectedly. |

## Tool Adaptation for Antigravity

- **Subagents:** Uses `invoke_subagent` with `TypeName: "self"` (full capabilities) or `"research"` (read-only).
- **Task Tracking:** Maintained via task checklists or artifacts (`write_to_file` / `replace_file_content`).
