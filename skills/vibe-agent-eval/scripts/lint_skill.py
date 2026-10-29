#!/usr/bin/env python3
"""Deterministic Linter for Agent Skills (agentskills.io & Google Agent Skills Standard).
Checks:
1. Valid YAML frontmatter with `name` (kebab-case) and `description` (<=1024 chars).
2. Description routing quality: includes What it does, When to use, and When NOT to use.
3. Body word count (<5,000 words to prevent Context Rot when co-loaded).
4. Skill Smells detection (excessive ALL-CAPS rules, 'a helpful skill for' anti-pattern).
"""

import re
import sys
import json
from pathlib import Path

def lint_skill_file(skill_md: Path) -> dict:
    issues = []
    warnings = []
    if not skill_md.exists():
        return {"valid": False, "issues": [f"File not found: {skill_md}"], "warnings": []}

    content = skill_md.read_text(encoding="utf-8")
    if not content.startswith("---"):
        issues.append("Missing YAML frontmatter opening '---' on line 1.")
        return {"valid": False, "issues": issues, "warnings": warnings}

    parts = content.split("---", 2)
    if len(parts) < 3:
        issues.append("Unclosed YAML frontmatter '---'.")
        return {"valid": False, "issues": issues, "warnings": warnings}

    frontmatter, body = parts[1], parts[2]
    name_match = re.search(r"^name:\s*(.+)$", frontmatter, re.MULTILINE)
    if not name_match:
        issues.append("Missing required 'name' field in frontmatter.")
    else:
        name = name_match.group(1).strip().strip("'").strip('"')
        if not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", name):
            warnings.append(f"Skill name '{name}' should be kebab-case (e.g., 'managing-databases').")

    if "description:" not in frontmatter:
        issues.append("Missing required 'description' field in frontmatter.")
    else:
        desc_text = frontmatter.split("description:", 1)[1].strip()
        if len(desc_text) > 1024:
            issues.append(f"Description length ({len(desc_text)} chars) exceeds 1024-char YAML limit.")
        lower_desc = desc_text.lower()
        if "when" not in lower_desc and "use" not in lower_desc:
            warnings.append("Description should explicitly state WHEN to use the skill.")
        if "not" not in lower_desc and "don't" not in lower_desc:
            warnings.append("Description should include a 'Do NOT use for...' clause to prevent over-triggering.")
        if lower_desc.startswith("a helpful skill") or lower_desc.startswith("this skill helps"):
            warnings.append("Skill smell: Front-load action verbs in description instead of 'A helpful skill for...'.")

    words = len(body.split())
    if words > 5000:
        issues.append(f"SKILL.md body has {words} words (>5,000 word limit). Move reference material to references/.")

    caps_count = len(re.findall(r"\b(?:ALWAYS|NEVER|MUST)\b", body))
    if caps_count > 8:
        warnings.append(f"Context Debt smell: Found {caps_count} ALL-CAPS imperatives. Prefer explaining the rationale or moving deterministic checks to scripts/.")

    return {
        "file": str(skill_md),
        "valid": len(issues) == 0,
        "word_count": words,
        "issues": issues,
        "warnings": warnings,
    }

if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("SKILL.md")
    result = lint_skill_file(target.resolve())
    print(json.dumps(result, indent=2))
    sys.exit(0 if result["valid"] else 1)
