---
name: rea-frida
description: Perform live dynamic binary instrumentation, hook running processes, intercept function calls and memory, and execute custom Frida scripts on Linux and Android targets.
---

# REA Frida Dynamic Instrumentation

Use this skill when static analysis is insufficient and you need to observe or manipulate running applications in real time (e.g., function parameter inspection, SSL unpinning, API hooking).

## Superpowers & Engines
- **Frida Core 17.23.2**: Integrated Node bindings and process runtime controller.
- **Local & Remote Device Support**: Attaches to local Linux processes, Android USB devices, or remote Frida servers.

## Primary Workflows & Tools

1. **Device & Process Discovery**:
   - `list_frida_devices`: Lists available target devices (local system, remote sockets, USB Android).
   - `list_frida_processes`: Discovers running PIDs and application identifiers.

2. **Run Scripts & Intercept Function Calls**:
   - `instrument_with_frida`: One-shot dynamic script injection that hooks functions and collects message logs for a bounded time window.
     ```bash
     rea instrument-with-frida --pid 1234 --script-file hook.js
     ```
   - `start_frida_session`: Starts an interactive persistent session (spawning target paused or attaching to running process).
   - `load_frida_script`: Injects a JavaScript instrumentation hook into the active session.
   - `resume_frida_session`: Resumes the paused target process execution.
   - `close_frida_session`: Gracefully unloads hooks and detaches from the target.

## Best Practices
- Spawned processes start paused to allow Frida scripts to hook before entrypoint execution.
- Always close active Frida sessions when finished to avoid orphaned target hooks.
