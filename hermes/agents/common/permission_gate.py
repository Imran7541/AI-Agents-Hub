#!/usr/bin/env python3
"""
Zero-Trust Human-in-the-Loop Permission Gate for Hermes Multi-Agent Swarm.
Enforces explicit human approval for high-risk, active network probes,
reverse engineering payloads, or third-party skill installations.
"""

import os
import sys
import json
import time
from datetime import datetime

AUDIT_LOG_FILE = os.path.expanduser("~/Documents/AI-Agents-Hub/hermes/logs/permission_audit.jsonl")

# ANSI Color Codes
CYAN = "\033[96m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
BOLD = "\033[1m"
RESET = "\033[0m"

def log_audit_entry(agent: str, operation: str, target: str, risk_level: str, approved: bool, reason: str = ""):
    """Log all approval requests to an append-only JSONL audit log."""
    try:
        os.makedirs(os.path.dirname(AUDIT_LOG_FILE), exist_ok=True)
        entry = {
            "timestamp": datetime.now().isoformat(),
            "agent": agent,
            "operation": operation,
            "target": target,
            "risk_level": risk_level,
            "approved": approved,
            "reason": reason
        }
        with open(AUDIT_LOG_FILE, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry) + "\n")
    except Exception as e:
        sys.stderr.write(f"Warning: Failed to write audit log: {e}\n")

def request_permission(agent_name: str, operation: str, target: str, risk_level: str = "MEDIUM", details: dict = None) -> bool:
    """
    Request explicit human authorization before executing an operation.
    Returns True if approved by user, False otherwise.
    """
    # Color badge for risk level
    if risk_level.upper() in ("HIGH", "CRITICAL"):
        risk_badge = f"{RED}{BOLD}[{risk_level.upper()} RISK]{RESET}"
    elif risk_level.upper() == "MEDIUM":
        risk_badge = f"{YELLOW}{BOLD}[{risk_level.upper()} RISK]{RESET}"
    else:
        risk_badge = f"{GREEN}{BOLD}[{risk_level.upper()} RISK]{RESET}"

    border = "=" * 65
    print(f"\n{YELLOW}{border}{RESET}")
    print(f"{BOLD}🛡️  HERMES ZERO-TRUST PERMISSION INTERCEPTOR{RESET} {risk_badge}")
    print(f"{border}")
    print(f"  {BOLD}Agent:{RESET}        {CYAN}{agent_name}{RESET}")
    print(f"  {BOLD}Operation:{RESET}    {operation}")
    print(f"  {BOLD}Target:{RESET}       {target}")
    if details:
        print(f"  {BOLD}Details:{RESET}")
        for k, v in details.items():
            print(f"    - {k}: {v}")
    print(f"{YELLOW}{border}{RESET}")

    # Check non-interactive environments
    if not sys.stdin.isatty():
        # Check environment flag for scripted non-interactive execution
        allow_env = os.environ.get("HERMES_AUTO_PERMIT", "").lower() in ("1", "true", "yes")
        if allow_env:
            print(f"{GREEN}Auto-authorized via HERMES_AUTO_PERMIT environment variable.{RESET}\n")
            log_audit_entry(agent_name, operation, target, risk_level, True, "Environment override (HERMES_AUTO_PERMIT)")
            return True
        else:
            print(f"{RED}Execution halted: Interactive TTY required for Zero-Trust permission approval.{RESET}\n")
            log_audit_entry(agent_name, operation, target, risk_level, False, "Non-interactive shell without override")
            return False

    try:
        prompt_msg = f"{BOLD}Do you approve this action? (y/N): {RESET}"
        answer = input(prompt_msg).strip().lower()
        is_approved = answer in ("y", "yes")
        if is_approved:
            print(f"{GREEN}✓ Action authorized by operator.{RESET}\n")
            log_audit_entry(agent_name, operation, target, risk_level, True, "Interactive human approval")
            return True
        else:
            print(f"{RED}✗ Action rejected by operator. Aborting.{RESET}\n")
            log_audit_entry(agent_name, operation, target, risk_level, False, "Interactive human rejection")
            return False
    except (KeyboardInterrupt, EOFError):
        print(f"\n{RED}✗ Interrupted by user. Aborting.{RESET}\n")
        log_audit_entry(agent_name, operation, target, risk_level, False, "User interrupted prompt")
        return False

if __name__ == "__main__":
    test_agent = sys.argv[1] if len(sys.argv) > 1 else "Sentinel-REA"
    test_op = sys.argv[2] if len(sys.argv) > 2 else "Active API Parameter Fuzzing"
    test_target = sys.argv[3] if len(sys.argv) > 3 else "https://api.example.com/v1"
    ok = request_permission(test_agent, test_op, test_target, "HIGH", {"Method": "POST", "Payloads": 150})
    sys.exit(0 if ok else 1)
