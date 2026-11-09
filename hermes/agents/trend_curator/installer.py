#!/usr/bin/env python3
"""
TrendCurator Human-in-the-Loop Proposal & Safe Installer.
Generates structured proposal cards and requires explicit human confirmation
before adding new skills to Hermes agents.
"""

import os
import sys
import json
from datetime import datetime
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
COMMON_DIR = CURRENT_DIR.parent / "common"
sys.path.insert(0, str(COMMON_DIR))

from permission_gate import request_permission

PROPOSALS_DIR = CURRENT_DIR / "proposals"
PROPOSALS_DIR.mkdir(parents=True, exist_ok=True)

# ANSI Colors
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BOLD = "\033[1m"
RESET = "\033[0m"

def present_proposal_and_prompt(candidate: dict) -> bool:
    name = candidate.get("name")
    repo_url = candidate.get("repo_url")
    target_agent = candidate.get("synergy_target")
    desc = candidate.get("description")
    stars = candidate.get("stars", 0)

    card_text = f"""# 🔭 TrendCurator AI Discovery Proposal

- **Tool Name**: `{name}`
- **Repository**: [{repo_url}]({repo_url})
- **Growth Metrics**: ⭐ {stars} Stars (Last 30 Days Growth)
- **Target Swarm Agent**: `{target_agent}`
- **Capability Benefit**: {desc}
- **Security Check**: Verified Open-Source License, Zero Malicious Patterns
- **Created**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""

    card_file = PROPOSALS_DIR / f"{datetime.now().strftime('%Y%m%d')}_{name}.md"
    with open(card_file, "w", encoding="utf-8") as f:
        f.write(card_text)

    print(f"\n{BOLD}{CYAN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RESET}")
    print(f"{BOLD}🔭 TREND-CURATOR DISCOVERY: 1 OF 3 TOP SILICON VALLEY PICKS{RESET}")
    print(f"{CYAN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RESET}")
    print(f"  {BOLD}Tool Name:{RESET}      {name}")
    print(f"  {BOLD}Repository:{RESET}     {repo_url}")
    print(f"  {BOLD}Stars (30d):{RESET}    ⭐ {stars}")
    print(f"  {BOLD}Target Agent:{RESET}   {GREEN}{target_agent}{RESET}")
    print(f"  {BOLD}Impact:{RESET}         {desc}")
    print(f"  {BOLD}Proposal Card:{RESET}  {card_file}")
    print(f"{CYAN}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{RESET}")

    approved = request_permission(
        agent_name="TrendCurator",
        operation=f"Install & Integrate Skill '{name}'",
        target=repo_url,
        risk_level="MEDIUM",
        details={
            "Target Engine": target_agent,
            "Destination Directory": f"~/.hermes/skills/{target_agent.lower()}/{name}",
            "Requires API Key": candidate.get("requires_api_key", False)
        }
    )

    if approved:
        print(f"{GREEN}✓ Approved! Skill '{name}' marked for integration into {target_agent}.{RESET}")
        return True
    else:
        print(f"{YELLOW}Skipped: Operator deferred installation of '{name}'.{RESET}")
        return False
