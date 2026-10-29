#!/usr/bin/env python3
"""Scaffolds the Mandatory Antigravity & Spec-Driven Development (SDD) directory structure
AND initializes GitHub Spec-Kit (.specify/ with Linux bash scripts) automatically.
"""

import argparse
import shutil
import subprocess
from pathlib import Path

GITIGNORE = """# Secrets & Environment
.env
.env.local
.env.*.local

# Python / Node / Build Artifacts
__pycache__/
*.py[cod]
.venv/
venv/
node_modules/
dist/
build/
.DS_Store
"""

ENV_EXAMPLE = """# Environment Variables Template
# Copy this file to .env and fill in real values. NEVER commit .env!
APP_ENV=development
LOG_LEVEL=INFO
GEMINI_API_KEY=[[GEMINI_API_KEY]]
DATABASE_URL=[[DATABASE_URL]]
"""

POLICIES_YAML = """# Zero-Trust Tool & Environment Gating Rules (Hybrid Policy Server)
environments:
  localhost:
    blocked_tools:
      - send_email
      - drop_database
  production:
    require_vibe_diff_approval:
      - execute_sql_migration
      - deploy_service
      - modify_iam_policy
roles:
  viewer:
    allowed_tools:
      - list_files
      - read_file
      - query_knowledge
  developer:
    allowed_tools:
      - "*"
"""


def scaffold(target_dir: Path, project_name: str) -> None:
    target_dir.mkdir(parents=True, exist_ok=True)
    for folder in ["specs", "docs", "notes", "config", "src", "tests"]:
        (target_dir / folder).mkdir(exist_ok=True)

    # Initialize GitHub Spec-Kit (.specify/) for Linux if specify CLI is installed
    specify_bin = shutil.which("specify") or str(Path.home() / ".local" / "bin" / "specify")
    if Path(specify_bin).exists() and not (target_dir / ".specify" / "scripts" / "bash").exists():
        subprocess.run(
            [
                specify_bin,
                "init",
                "--here",
                "--integration",
                "agy",
                "--script",
                "sh",
                "--force",
                "--non-interactive",
            ],
            cwd=str(target_dir),
            check=False,
        )
        print(f"[INITIALIZED SPEC-KIT] {target_dir / '.specify'}")

    files = {
        ".gitignore": GITIGNORE,
        ".env.example": ENV_EXAMPLE,
        "config/policies.yaml": POLICIES_YAML,
        "docs/ARCHITECTURE.md": f"# {project_name} — Architecture Blueprint\n\n## 1. System Overview\n\n## 2. Tech Stack & Pinned Versions\n\n## 3. Data & Security Boundaries\n",
        "notes/PROJECT_STATE.md": f"# Project State: {project_name}\n\n## Completed\n- [x] Initialized mandatory SDD & Spec-Kit directory architecture.\n\n## Pending / Next Steps\n- [ ] Run `/speckit-specify` or draft initial feature specification in `specs/`.\n",
        "notes/AGENT_HANDOVER.md": f"Initialized `{project_name}` at `{target_dir}` with the standard Antigravity SDD & Spec-Kit architecture (`.specify/`, `specs/`, `docs/`, `notes/`, `config/policies.yaml`, `src/`, `tests/`). Next step: run `/speckit-specify` and `/speckit-plan` before implementing in `src/`.\n",
    }

    for rel_path, content in files.items():
        file_path = target_dir / rel_path
        if not file_path.exists():
            file_path.write_text(content, encoding="utf-8")
            print(f"[CREATED] {file_path}")
        else:
            print(f"[SKIPPED] {file_path} (already exists)")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Scaffold SDD + Spec-Kit project structure.")
    parser.add_argument("path", help="Target project directory path")
    parser.add_argument("--name", default="New-Project", help="Project name")
    args = parser.parse_args()
    scaffold(Path(args.path).resolve(), args.name)
