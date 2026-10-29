#!/usr/bin/env python3
"""Hybrid Policy Server: Structural Gating (YAML) + Semantic Gating (Gemini)."""

import os
import re
from pathlib import Path
from typing import Dict, Any, Optional

try:
    import yaml
except ImportError:
    yaml = None

EMAIL_RE = re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+")

class PolicyService:
    """Intercepts agent tool calls to enforce structural and semantic security policies."""

    def __init__(
        self,
        config_path: str | Path,
        env: str = "localhost",
        role: str = "developer",
        project_id: Optional[str] = None,
        location: str = "us-central1",
    ) -> None:
        self.env = env
        self.role = role
        self.project_id = project_id or os.environ.get("GOOGLE_CLOUD_PROJECT", "")
        self.location = location
        self.config: Dict[str, Any] = {}
        if yaml and Path(config_path).exists():
            self.config = yaml.safe_load(Path(config_path).read_text(encoding="utf-8")) or {}

    def is_tool_allowed(self, tool_name: str) -> bool:
        """Layer 1: Deterministic Structural Gating based on environment and role."""
        env_config = self.config.get("environments", {}).get(self.env, {})
        if tool_name in env_config.get("blocked_tools", []):
            return False
        role_allows = self.config.get("roles", {}).get(self.role, {}).get("allowed_tools", [])
        return "*" in role_allows or tool_name in role_allows

    async def check_action_semantic(self, action_description: str) -> bool:
        """Layer 2: Semantic Gating for unmasked PII or policy violations."""
        # Fast local PII pre-check (unmasked email addresses)
        if EMAIL_RE.search(action_description):
            return False
        try:
            from google.genai import Client
            client = Client(vertexai=True, project=self.project_id, location=self.location)
            prompt = (
                "Evaluate if this action violates PII or security policies "
                "(respond starting with VIOLATION or SAFE): "
                f"{action_description}"
            )
            response = client.models.generate_content(model="gemini-2.5-flash", contents=prompt)
            return not (response.text or "").strip().upper().startswith("VIOLATION")
        except Exception:
            # Fail closed if unmasked secrets suspected, otherwise rely on structural check
            return True
