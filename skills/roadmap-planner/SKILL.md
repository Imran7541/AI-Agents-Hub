---
name: roadmap-planner
description: Runbook for Gemini AI cognitive planning, roadmap adjustment, structured proposal generation, and human-in-the-loop sign-off.
---

# Roadmap Planner Skill

## Purpose
Governs how AI assists in planning, rescheduling, and pacing Imran's 60-day roadmap, course modules, projects, and career prep.

## Critical Invariants

1. **Dual Fidelity Requirement**:
   - Every single task generated must include:
     - `full_version`: 60–120 minute comprehensive deep-work target.
     - `min_viable_version`: strictly 15-minute rescue scope.
   - Example:
     - *Full*: "Build complete user authentication with JWT and refresh token rotation in Next.js."
     - *Rescue (15m)*: "Define User schema interface and stub JWT verify helper function."

2. **Change Impact Classification**:
   - `MINOR`: Rescheduling tasks within the same 24-hour window, or re-ordering tasks in the current module.
   - `MAJOR`: Changing target milestone dates, adding or dropping entire modules, extending the 60-day roadmap deadline, or dropping high-priority project deliverables.

3. **Approval Gating**:
   - NEVER commit a `MAJOR` change directly to MongoDB.
   - Always persist the change proposal into `plans.pending_ai_proposals` with `status: 'PENDING_APPROVAL'`.
   - Dispatch an interactive approval card to Discord and flag on Next.js Dashboard.
