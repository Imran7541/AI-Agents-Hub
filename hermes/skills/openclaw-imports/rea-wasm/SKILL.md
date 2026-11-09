---
name: rea-wasm
description: Reverse engineer WebAssembly (.wasm) modules, disassemble bytecode to readable WebAssembly Text (.wat), validate modules, and compare interfaces using WABT.
---

# REA WebAssembly Reverse Engineering

Use this skill when auditing or reverse engineering WebAssembly (.wasm) artifacts, WebAssembly crypto logic, game engines, or browser WASM binaries.

## Superpowers & Engines
- **WABT 1.0.42 (WebAssembly Binary Toolkit)**: Official toolchain providing `wasm2wat`, `wasm-objdump`, and `wasm-validate`.
- **Interface & Glue Comparison**: Evaluates JS glue code bindings against declared WASM imports and exports.

## Primary Workflows & Tools

1. **WASM Module Inspection & Disassembly**:
   - `inspect_wasm_artifact`: Validates the WASM binary, inspects sections (types, functions, tables, memory, globals, exports), and disassembles bytecode into human-readable WAT text.
     ```bash
     rea inspect-wasm-artifact /path/to/module.wasm --format json
     ```
   - For large WASM binaries, request `detail: "summary"` first to view sections and function counts without dumping megabytes of text.
   - Associate JavaScript glue files via `glue_paths: ["/path/to/glue.js"]` to map bindings.

2. **WASM Interface Comparison**:
   - `compare_wasm_interfaces`: Compares two WASM modules (or version updates) to find modified imports, exports, signatures, and memory layouts.

## Best Practices
- WASM does not run through `open_binary`. Always use target-free `inspect_wasm_artifact`.
- Use the returned WAT code to trace algorithms, encryption routines, or data packing logic.
