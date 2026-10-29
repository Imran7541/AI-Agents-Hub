---
name: recovery-engine
description: Protocol for handling missed tasks, activating 15-minute Rescue Mode, managing consecutive miss escalations, and preventing burnout.
---

# Recovery Engine Skill

## Purpose
The Recovery Engine ensures that missed tasks never compound into demoralization, abandonment, or guilt. It translates missed sessions into objective recovery routines and enforces the 15-minute Rescue Mode.

## State Transitions & Actions

### 1. Single Miss Protocol (Consecutive Misses = 1)
- **State**: Task transitions from `SCHEDULED` -> `MISSED`.
- **Action**: Empathetic Discord check-in offering 3 quick choices:
  - Run 15-minute rescue version now.
  - Reschedule to next open slot.
  - Log blocker.

### 2. Repeated Misses Protocol (Consecutive Misses >= 2)
- **State**: User flagged as `IN_RECOVERY_MODE`.
- **System Actions**:
  - Automatically halt upcoming deep-work blocks for 24-48 hours.
  - Convert active daily plan to 15-Minute Rescue Mode units only.
  - Prompt Gemini AI to formulate an adaptive **Load Shedding Proposal**:
    - Defer secondary projects.
    - Focus exclusively on maintaining the core habit streak.
    - Reduce cognitive friction until velocity stabilizes.
- **Exit Criteria**:
  - Completing 2 consecutive days with at least 1 verified `COMPLETED` or `PARTIAL` task restores standard operational mode.
