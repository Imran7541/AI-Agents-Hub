#!/usr/bin/env python3
"""
TrendCurator Ranking & Duplicate Filter Engine.
Scores candidate AI repositories and guarantees only the top 1-3 breakthrough
tools are nominated per cycle.
"""

import os
from pathlib import Path

HERMES_ROOT = Path("/home/emran/Documents/AI-Agents-Hub/hermes").resolve()
SKILLS_DIR = HERMES_ROOT / "skills"

def get_existing_skill_names():
    """Retrieve list of currently installed Hermes skills to avoid duplicates."""
    installed = set()
    if SKILLS_DIR.exists():
        for item in SKILLS_DIR.glob("**/*"):
            if item.is_dir() and (item / "SKILL.md").exists():
                installed.add(item.name.lower())
    return installed

def score_and_rank_candidates(candidates: list) -> list:
    """
    Ranks candidates by growth, agent synergy, and originality.
    Returns top 1-3 candidates.
    """
    existing = get_existing_skill_names()
    filtered = []

    for c in candidates:
        name = c.get("name", "").lower()
        if name in existing:
            continue
        
        # Calculate score
        stars = c.get("stars", 0)
        forks = c.get("forks", 0)
        synergy = c.get("synergy_target", "SpecDevCore")
        
        # Weighted score
        score = (stars * 1.0) + (forks * 2.0)
        if c.get("is_breakthrough"):
            score += 500

        c["calculated_score"] = score
        filtered.append(c)

    filtered.sort(key=lambda x: x["calculated_score"], reverse=True)
    return filtered[:3]
