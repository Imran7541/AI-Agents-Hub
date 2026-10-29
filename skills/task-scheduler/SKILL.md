---
name: task-scheduler
description: Guidelines and runbook for scheduling tasks, managing notification cooldowns, enforcing quiet hours, and guaranteeing idempotent dispatch.
---

# Task Scheduler Skill

## Purpose
This skill equips agents with the exact rules and algorithms required to manage scheduled execution, proactive reminders, and anti-spam controls in IMRANOS.

## Core Rules

1. **Idempotency Guarantee**:
   - Every scheduled notification must use a deterministic lock key formatted as:
     `remind:{taskId}:{scheduledSlotDate}`
   - Before dispatching any reminder to Discord, check if `reminder_sent_at` is set on the task document.
   - Use atomic database updates: `{ status: 'SCHEDULED', reminder_sent_at: { $exists: false } }`.

2. **Quiet Hours Enforcement**:
   - Check `settings.quiet_hours`.
   - If user local time falls within `[start_time, end_time]`, withhold proactive audible notifications.
   - Buffer non-urgent alerts until the morning kickoff window (`08:30`).

3. **Notification Throttling (Anti-Spam)**:
   - Enforce a minimum interval of 45 minutes (`settings.min_minutes_between_pings`) between non-user-initiated Discord pings.
   - Cap total proactive daily reminders at `settings.max_daily_reminders` (default: 6).
   - If multiple tasks are due simultaneously, rollup into a single summary card rather than multiple pings.
