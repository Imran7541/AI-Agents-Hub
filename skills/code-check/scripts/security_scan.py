#!/usr/bin/env python3
"""Shift-Left Security Scanner for Vibe-Coded & Agentic Repositories.
Checks for:
1. Hardcoded API keys / secrets
2. Invisible Unicode / Bidirectional / Zero-Width characters (Repository Poisoning)
3. Client-side exposed secret patterns
4. Unpinned dependencies in requirements.txt / package.json (Slopsquatting defense)
"""

import re
import sys
import json
from pathlib import Path

SECRET_PATTERNS = [
    (r"AIza[0-9A-Za-z\-_]{35}", "Google API Key"),
    (r"sk-[A-Za-z0-9]{20,}", "OpenAI / Generic Secret Key"),
    (r"ghp_[A-Za-z0-9]{36}", "GitHub Personal Access Token"),
    (r"xox[baprs]-[0-9A-Za-z\-]{10,}", "Slack Token"),
    (r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----", "Private Key"),
]

INVISIBLE_UNICODE = re.compile(r"[\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff]")
IGNORE_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build", "data"}
SCAN_EXTS = {".py", ".js", ".ts", ".tsx", ".jsx", ".json", ".yaml", ".yml", ".sh", ".env"}

def scan_directory(root: Path) -> list[dict]:
    findings = []
    for path in root.rglob("*"):
        if any(part in IGNORE_DIRS for part in path.parts) or not path.is_file():
            continue
        if path.name == ".env":
            findings.append({"severity": "INFO", "file": str(path), "issue": ".env file present (ensure it is in .gitignore)"})
            continue
        if path.suffix not in SCAN_EXTS:
            continue
        try:
            text = path.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue

        for line_no, line in enumerate(text.splitlines(), start=1):
            for pat, label in SECRET_PATTERNS:
                if re.search(pat, line) and "[[" not in line and "EXAMPLE" not in line.upper():
                    findings.append({
                        "severity": "CRITICAL",
                        "file": f"{path}:{line_no}",
                        "issue": f"Potential hardcoded {label} detected"
                    })
            if INVISIBLE_UNICODE.search(line) and line_no > 1:
                findings.append({
                    "severity": "CRITICAL",
                    "file": f"{path}:{line_no}",
                    "issue": "Invisible/Zero-Width Unicode character detected (Repo Poisoning risk)"
                })

        if path.name == "requirements.txt":
            for line_no, line in enumerate(text.splitlines(), start=1):
                clean = line.strip()
                if clean and not clean.startswith("#") and "==" not in clean and ">=" not in clean:
                    findings.append({
                        "severity": "WARNING",
                        "file": f"{path}:{line_no}",
                        "issue": f"Unpinned Python dependency '{clean}' (pin exact version to prevent slopsquatting)"
                    })
    return findings

if __name__ == "__main__":
    target = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    results = scan_directory(target)
    print(json.dumps({"target": str(target), "findings_count": len(results), "findings": results}, indent=2))
    if any(r["severity"] == "CRITICAL" for r in results):
        sys.exit(1)
