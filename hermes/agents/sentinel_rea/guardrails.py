#!/usr/bin/env python3
"""
Sentinel-REA Guardrails & Interceptor Bridge.
Wraps security-critical commands and tools with Zero-Trust authorization.
"""

import os
import sys
from pathlib import Path

CURRENT_DIR = Path(__file__).resolve().parent
COMMON_DIR = CURRENT_DIR.parent / "common"
sys.path.insert(0, str(COMMON_DIR))

from permission_gate import request_permission

def enforce_gate(operation: str, target: str, risk: str = "HIGH", details: dict = None) -> bool:
    """Wrapper function to enforce human-in-the-loop permission gate."""
    return request_permission(
        agent_name="Sentinel-REA",
        operation=operation,
        target=target,
        risk_level=risk,
        details=details
    )

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: guardrails.py <operation> <target> [risk_level]")
        sys.exit(1)
    op = sys.argv[1]
    tgt = sys.argv[2]
    risk = sys.argv[3] if len(sys.argv) > 3 else "HIGH"
    ok = enforce_gate(op, tgt, risk)
    sys.exit(0 if ok else 1)
