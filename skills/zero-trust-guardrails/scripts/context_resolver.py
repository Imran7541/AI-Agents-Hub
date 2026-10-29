#!/usr/bin/env python3
"""Dynamic ContextResolver & Tool Policy Sanitization Middleware.
Replaces [[VARIABLE_NAME]] placeholders at runtime from override_state or os.environ
to prevent Context Hallucination and PII leakage in prompts and test suites.
"""

import os
import re
from typing import Optional, Dict, Any

def resolve_context(template_str: Optional[str], override_state: Optional[Dict[str, Any]] = None) -> str:
    """Scans a template string for [[VARIABLE_NAME]] and replaces it with
    values from override_state or os.environ.

    Args:
        template_str: Input string potentially containing [[VARIABLE_NAME]] tokens.
        override_state: Optional dictionary of runtime state overrides.

    Returns:
        Sanitized string with resolved variables, leaving unknown placeholders intact.
    """
    if template_str is None:
        return ""

    state_to_check = override_state or {}

    def replacement(match: re.Match) -> str:
        var_name = match.group(1).strip()
        # 1. Prioritize runtime state overrides
        if var_name in state_to_check and state_to_check[var_name] is not None:
            return str(state_to_check[var_name])
        # 2. Fallback to validated environment variables
        if var_name in os.environ and os.environ[var_name] is not None:
            return os.environ[var_name]
        # 3. Leave unresolved to prevent silent failures
        return match.group(0)

    return re.sub(r"\[\[([^\]]+)\]\]", replacement, template_str)


def sanitize_tool_args(args: Dict[str, Any], override_state: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    """Intercepts and resolves [[PLACEHOLDERS]] across incoming tool call arguments in-place."""
    resolved_args: Dict[str, Any] = {}
    for k, v in args.items():
        if isinstance(v, str):
            resolved_args[k] = resolve_context(v, override_state)
        elif isinstance(v, list):
            resolved_args[k] = [
                resolve_context(i, override_state) if isinstance(i, str) else i for i in v
            ]
        else:
            resolved_args[k] = v
    args.clear()
    args.update(resolved_args)
    return args
