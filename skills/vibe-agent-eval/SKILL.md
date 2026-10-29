---
name: vibe-agent-eval
description: >-
  Evaluates AI agents and Agent Skills across the 7 Vibe Coding Evaluation Dimensions
  and the 4 Skill Eval Coverage gates (Trigger, Execution, Regression, Token Budget).
  Includes an automated Skill Linter and Evaluation-Driven Development (EDD) JSON
  templates. Use when testing skills, validating SKILL.md quality, or building agent
  eval suites. Do NOT use for simple static syntax linting of non-agent code.
---

# Vibe Coding Agent & Skill Evaluation Framework (`vibe-agent-eval`)

## When to Use
- Authoring or auditing an Agent Skill (`SKILL.md`) before promoting it from Draft to Action-Allowed.
- Writing **Evaluation-Driven Development (EDD)** JSON test cases (3 cases upfront: 2 positive triggers, 1 negative trigger) before coding a skill or agent.
- Evaluating an agent across the **7 Dimensions**:
  1. *Intent Satisfaction* (Session-prefix derived rubric)
  2. *Functional Correctness* (Build, tests, linters)
  3. *Visual / Behavioral Correctness* (Rendered UI via Browser/Playwright + Multimodal judge)
  4. *Cost & Efficiency* (Tokens, latency, turns-to-converge)
  5. *Code Quality & Conventions*
  6. *Trajectory Quality* (`EXACT` / `IN_ORDER` / `ANY_ORDER`)
  7. *Self-Repair Behavior* (Fixes root cause without deleting tests)

## When NOT to Use
- Routine CSS or formatting tweaks that do not involve skills or agent evaluation.

## Workflow
1. **Invert the Workflow (Evaluation-Driven Development)**:
   - Copy [eval_case_template.json](./assets/eval_case_template.json) and write 3 JSON evaluation cases (Input, Expected Skill, Expected Tool Trajectory, Expected Output Rubric) BEFORE writing the `SKILL.md` body.
2. **Lint & Audit the Skill**:
   - Run the deterministic Skill Linter to check YAML frontmatter, description length (≤1024 chars), trigger clauses (what + when + when-not), word count (<5,000 words), and "Skill Smells":
     ```bash
     python3 ~/.gemini/config/skills/vibe-agent-eval/scripts/lint_skill.py /path/to/skill/SKILL.md
     ```
3. **Enforce the Read / Draft / Act Graduation Ladder**:
   - **Read-Only**: ≥90% trigger accuracy + LLM-as-Judge (with swapped positions to eliminate ordering bias).
   - **Draft-Only**: Golden dataset + human review.
   - **Action-Allowed**: Adversarial red-teaming + `IN_ORDER`/`EXACT` trajectory check + sustained `pass^k` across co-loaded skills.
