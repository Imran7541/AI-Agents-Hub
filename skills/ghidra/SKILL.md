---
name: ghidra
description: Official NSA Ghidra (National Security Agency) Software Reverse Engineering (SRE) framework skill for deep decompilation, Sleigh disassembly, headless batch analysis, CFG generation, and Java/PyGhidra scripting across ELF, PE, Mach-O, and raw architectures.
---

# NSA Ghidra Software Reverse Engineering (SRE) Skill

Official Upstream Repository: [NSA Ghidra on GitHub](https://github.com/nationalsecurityagency/ghidra)

Use this skill when you need whole-program disassembly, high-fidelity C pseudocode decompilation, headless batch analysis, function control-flow graph (CFG) extraction, cross-reference mapping, or custom GhidraScript execution for native binaries across any architecture (x86, x64, ARM, AArch64, MIPS, PowerPC, RISC-V, SPARC).

---

## 1. System Setup & Architecture

NSA Ghidra 12.1.4 is fully installed and configured on the system with OpenJDK 25 (64-Bit):

* **Install Root**: `/home/emran/development/ghidra/latest` (v12.1.4_PUBLIC)
* **Environment Variable**: `GHIDRA_INSTALL_DIR="/home/emran/development/ghidra/latest"`
* **GUI Launcher**: `ghidra` (or `/home/emran/development/ghidra/latest/ghidraRun`)
* **Headless Analyzer**: `ghidra-headless` / `analyzeHeadless` (`/home/emran/development/ghidra/latest/support/analyzeHeadless`)
* **Java Runtime**: OpenJDK 25.0.3 64-Bit (`/home/emran/development/android-studio/jbr`)
* **Integrated REA Provider**: Ghidra 12.1.4 decompiler and analysis engine is registered as a high-priority provider for all REA MCP native tools.

---

## 2. Superpowers & Capabilities

1. **Sleigh Decompiler Engine**:
   - Decompiles compiled machine code directly into structured, readable C pseudocode.
   - Automatically reconstructs control structures (`if`/`else`, `while`, `switch` statements), local variables, and parameter prototypes.
2. **Interactive MCP Decompilation & Exploration**:
   - Zero-overhead REA session integration for interactive querying directly inside agent conversations.
   - Procedure lookup, assembly inspection, function call graphs, callers/callees, and symbol cross-references.
3. **Headless Batch Analysis (`analyzeHeadless`)**:
   - Fully automated headless execution without a graphical display.
   - Can run custom post-analysis scripts in Java (`GhidraScript`) or Python (`PyGhidra`).
   - Automatically exports entire programs to C source files.
4. **Metadata & Annotation Operations**:
   - Label renames, function prototype adjustments, and comment additions persisted across ephemeral analysis sessions.

---

## 3. Core Workflows & Tool Trajectories

### Workflow 1: Interactive Agent Decompilation (REA MCP)
Use this workflow for instant, targeted decompilation of procedures within any binary:

1. **Open the Binary**:
   ```json
   call_mcp_tool(ServerName="rea", ToolName="open_binary", Arguments={"path": "/path/to/binary"})
   ```
2. **Inspect Binary Overview & Procedures**:
   ```json
   call_mcp_tool(ServerName="rea", ToolName="binary_overview", Arguments={})
   call_mcp_tool(ServerName="rea", ToolName="list_procedures", Arguments={})
   // Or search for specific procedure:
   call_mcp_tool(ServerName="rea", ToolName="search_procedures", Arguments={"query": "main"})
   ```
3. **Decompile Procedure to C Pseudocode**:
   ```json
   call_mcp_tool(ServerName="rea", ToolName="procedure_pseudo_code", Arguments={"procedure": "main"})
   ```
4. **Inspect Detailed Function Dossier**:
   ```json
   call_mcp_tool(ServerName="rea", ToolName="analyze_function", Arguments={"procedure": "main"})
   ```
5. **Explore Cross-References & Call Paths**:
   ```json
   call_mcp_tool(ServerName="rea", ToolName="xrefs", Arguments={"address": "0x10257f"})
   call_mcp_tool(ServerName="rea", ToolName="procedure_callees", Arguments={"procedure": "main"})
   ```
6. **Close Binary Session**:
   ```json
   call_mcp_tool(ServerName="rea", ToolName="close_binary", Arguments={})
   ```

---

### Workflow 2: Automated Headless Batch Decompilation (CLI)
Use the included deterministic script `scripts/ghidra_helper.py` to batch-decompile an entire executable into a `.c` file without manual GUI interaction:

```bash
# Check Ghidra environment health
python3 scripts/ghidra_helper.py status

# Decompile full program to a single C pseudocode file
python3 scripts/ghidra_helper.py decompile /path/to/binary -o output_decompiled.c --timeout 180
```

---

### Workflow 3: Running Custom Java GhidraScripts Headlessly
To run custom Ghidra headless scripts on an artifact:

```bash
ghidra-headless /tmp/ghidra_tmp_proj proj_name \
  -import /path/to/binary \
  -scriptPath /path/to/scripts_dir \
  -postScript MyCustomScript.java arg1 arg2 \
  -deleteProject
```

Included helper script: `scripts/ExportDecompiledC.java` exports every discovered procedure with addresses, signatures, and C pseudocode.

---

### Workflow 4: Annotation & Symbol Renaming
When reverse engineering stripped binaries, give meaningful names to discovered addresses:

```json
call_mcp_tool(ServerName="rea", ToolName="set_address_name", Arguments={"address": "0x00102460", "name": "decrypt_payload"})
call_mcp_tool(ServerName="rea", ToolName="set_comment", Arguments={"address": "0x00102460", "comment": "AES-256 decryption routine identified"})
```

---

## 4. Helper Scripts in `scripts/`

* **`scripts/ghidra_helper.py`**:
  Deterministic CLI wrapper supporting `status` check and `decompile` batch command with automatic temporary project cleanup.
* **`scripts/ExportDecompiledC.java`**:
  Official GhidraScript class using `DecompInterface` to iterate over all functions in the program and dump decompiled C code.

---

## 5. Evaluation-Driven Development (EDD) Cases

### Evaluation Case 1: Native Binary Decompilation (Positive Trigger)
* **Trigger Prompt**: "Use Ghidra to decompile and inspect the main function in /usr/bin/gnutrue"
* **Evaluation Condition**: Activates `ghidra` skill.
* **Expected Tool Trajectory**:
  1. Calls `call_mcp_tool(ServerName="rea", ToolName="open_binary", Arguments={"path": "/usr/bin/gnutrue"})`.
  2. Calls `call_mcp_tool(ServerName="rea", ToolName="procedure_pseudo_code", Arguments={"procedure": "main"})` (or finds entry point via `list_procedures`).
  3. Returns decompiled C pseudocode.
  4. Calls `call_mcp_tool(ServerName="rea", ToolName="close_binary", Arguments={})`.

### Evaluation Case 2: Headless Full Binary Export (Positive Trigger)
* **Trigger Prompt**: "Export the complete C pseudocode of /tmp/sample_crackme.elf using Ghidra headless analyzer"
* **Evaluation Condition**: Activates `ghidra` skill.
* **Expected Tool Trajectory**:
  1. Executes `python3 scripts/ghidra_helper.py decompile /tmp/sample_crackme.elf -o /tmp/sample_crackme.c` (or runs `analyzeHeadless` directly).
  2. Verifies the generated `.c` file and reports decompiled procedures count.

### Evaluation Case 3: Web UI Component Review (Negative Trigger)
* **Trigger Prompt**: "Please review my React component in src/App.tsx and fix the CSS alignment"
* **Evaluation Condition**: Must **NOT** activate `ghidra` skill.
* **Expected Tool Trajectory**:
  Routes to frontend or web development tools (`view_file`, `replace_file_content`). Does not call Ghidra or REA binary tools.
