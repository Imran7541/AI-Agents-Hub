---
name: rea-binary
description: Reverse engineer native C/C++ binaries (ELF, PE, Mach-O), decompile to pseudocode, analyze exploit mitigations (NX, PIE, Canary, RELRO), and execute low-level analysis via Ghidra, Pwntools, Rizin, and GDB.
---

# REA Binary Reverse Engineering

Use this skill when analyzing native executables, shared libraries (.so, .dll, .dylib), object files, or ELF layout.

## Superpowers & Engines
- **Ghidra 12.1.4 (OpenJDK 25)**: Whole-program C/C++ decompilation, assembly, CFG, callers/callees, xrefs.
- **Pwntools 4.15.0 & Unicorn 2.1.2**: Static ELF layout, segments, sections, relocations, symbols, and mitigation audits (NX, PIE, Stack Canary, Full RELRO).
- **Rizin 0.9.1**: Fast command-based binary inspection, strings, headers, and interactive debugging.
- **GNU objdump & GDB**: Native BFD target disassembly and persistent inferior debugging on Linux.

## Primary Workflows & Tools

1. **Ghidra Deep Decompilation**:
   - `open_binary`: Binds the target binary to the active REA analysis session.
   - `binary_overview`: Retrieves binary architecture, compiler, sections, and metadata.
   - `list_procedures` / `search_procedures`: Finds procedures, entry points, and exported symbols.
   - `procedure_pseudo_code`: Produces readable C pseudocode from machine instructions.
   - `analyze_function`: Comprehensive summary of function parameters, local variables, and incoming/outgoing calls.
   - `xrefs`: Maps all cross-references to a specific memory address or symbol.
   - `close_binary`: Cleans up the active Ghidra session when finished.

2. **Binary Layout & Exploit Mitigations (Pwntools Engine)**:
   - `inspect_binary_layout`: Analyzes ELF headers, sections, GOT/PLT, relocations, and mitigation flags.
     ```bash
     rea inspect-binary-layout /path/to/binary --format json
     ```

3. **Fast Command & Rizin Inspection**:
   - `execute_rizin_command`: Runs targeted Rizin commands (`iI`, `iS`, `izz`, `afl`, `pdf`).
     ```bash
     rea execute-rizin-command /path/to/binary iI
     ```

4. **Linux Debugging**:
   - `start_gdb_session` / `gdb_console`: Interactive Linux process debugging via GDB MI.

## Best Practices
- Close active binary sessions with `close_binary` when completed.
- Check exploit mitigations first using `inspect_binary_layout` to identify compiler hardening.
