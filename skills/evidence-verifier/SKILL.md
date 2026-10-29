---
name: evidence-verifier
description: Protocol for validating lightweight proof of task completion (Git commit, screenshot, terminal output, note) before permitting state transition to COMPLETED.
---

# Evidence Verifier Skill

## Purpose
In IMRANOS, typing `/done` does not blindly mark a task complete. This skill governs the verification and acceptance criteria for proof of work, ensuring accountability while keeping cognitive friction minimal.

## Supported Evidence Types & Verification Rules

1. **`GIT_COMMIT`**:
   - Must be a valid GitHub/GitLab commit URL or standard 7-40 character hexadecimal commit hash.
   - Example: `https://github.com/imran/imran-os/commit/a1b2c3d4e5f6...` or `a1b2c3d`
   - Automated check: Regex validation `^(https?:\/\/(github|gitlab)\.com\/.+\/commit\/[a-f0-9]+|[a-f0-9]{7,40})$`.

2. **`SCREENSHOT`**:
   - Must be a valid Discord attachment URL or hosted image URL (`.png`, `.jpg`, `.jpeg`, `.webp`).
   - Bot caches thumbnail metadata and attaches to the audit event.

3. **`TERMINAL_OUTPUT`**:
   - Must contain terminal logs or test results demonstrating passing criteria (e.g. `PASS src/task.test.ts`, `Build succeeded in 2.4s`).
   - Minimum length: 20 characters.

4. **`NOTE`**:
   - Written synthesis of what was learned, designed, or resolved.
   - Minimum length: 30 characters (prevents lazy submissions like "done" or "finished").

## Emergency Override Protocol
- If a user lacks internet, has an emergency, or cannot provide proof:
  - User can submit `/done override:true reason:"Traveling without laptop"`.
  - The system records state as `COMPLETED`, but marks `evidence.verified = false` and flags the task event as an `UNVERIFIED_OVERRIDE` for retrospective review.
