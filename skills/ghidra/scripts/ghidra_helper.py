#!/usr/bin/env python3
"""
NSA Ghidra Agent Skill Automation Helper.
Provides deterministic CLI operations for inspecting, executing headless decompilation,
and querying NSA Ghidra 12.1.4 without requiring a graphical display.
"""

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def get_ghidra_dir() -> Path:
    """Resolve the Ghidra installation root directory."""
    install_dir = os.environ.get("GHIDRA_INSTALL_DIR")
    if install_dir and os.path.isdir(install_dir):
        return Path(install_dir).resolve()
    
    # Fallback to known local standard installation path
    fallback = Path("/home/emran/development/ghidra/latest")
    if fallback.is_dir():
        return fallback.resolve()

    # Search PATH
    which_res = shutil.which("analyzeHeadless")
    if which_res:
        candidate = Path(which_res).resolve().parent.parent
        if (candidate / "Ghidra").is_dir():
            return candidate

    raise RuntimeError(
        "GHIDRA_INSTALL_DIR is not set or valid. Please set GHIDRA_INSTALL_DIR=/path/to/ghidra"
    )


def check_status() -> dict:
    """Check health and environment of NSA Ghidra and Java runtime."""
    status = {
        "ghidra_installed": False,
        "ghidra_dir": None,
        "headless_analyzer": None,
        "java_version": None,
        "rea_provider_available": False,
    }

    try:
        ghidra_dir = get_ghidra_dir()
        status["ghidra_dir"] = str(ghidra_dir)
        status["ghidra_installed"] = True
        
        headless = ghidra_dir / "support" / "analyzeHeadless"
        if headless.is_file() and os.access(headless, os.X_OK):
            status["headless_analyzer"] = str(headless)

        # Java runtime check
        java_cmd = shutil.which("java")
        if java_cmd:
            proc = subprocess.run(
                ["java", "-version"],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                check=False
            )
            first_line = proc.stderr.splitlines()[0] if proc.stderr else "Unknown"
            status["java_version"] = first_line

        # REA CLI check
        rea_cmd = shutil.which("rea")
        if rea_cmd:
            proc = subprocess.run(
                ["rea", "capabilities", "--format", "json"],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                check=False
            )
            if proc.returncode == 0 and "ghidra" in proc.stdout.lower():
                status["rea_provider_available"] = True
    except Exception as exc:
        status["error"] = str(exc)

    return status


def run_headless_decompile(
    binary_path: str,
    output_path: str = None,
    timeout_sec: int = 180,
    script_path: str = None
) -> str:
    """Run Ghidra analyzeHeadless with ExportDecompiledC.java to export full C pseudocode."""
    target_bin = Path(binary_path).resolve()
    if not target_bin.is_file():
        raise FileNotFoundError(f"Target binary not found: {target_bin}")

    if not output_path:
        output_path = f"{target_bin.stem}.decompiled.c"
    output_file = Path(output_path).resolve()

    ghidra_dir = get_ghidra_dir()
    headless_bin = ghidra_dir / "support" / "analyzeHeadless"

    if not script_path:
        # Default to script in the same directory as this helper
        script_dir = Path(__file__).resolve().parent
    else:
        script_dir = Path(script_path).resolve()

    java_script = script_dir / "ExportDecompiledC.java"
    if not java_script.is_file():
        raise FileNotFoundError(f"Decompilation script not found: {java_script}")

    # Create temporary directory for Ghidra project
    temp_proj_dir = Path(tempfile.mkdtemp(prefix="ghidra_batch_"))
    proj_name = f"proj_{target_bin.stem}"

    cmd = [
        str(headless_bin),
        str(temp_proj_dir),
        proj_name,
        "-import",
        str(target_bin),
        "-scriptPath",
        str(script_dir),
        "-postScript",
        "ExportDecompiledC.java",
        str(output_file),
        "-deleteProject",
        "-analysisTimeoutPerFile",
        str(timeout_sec)
    ]

    print(f"[*] Starting NSA Ghidra headless decompiler on {target_bin}...")
    try:
        proc = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            timeout=timeout_sec + 30,
            check=False
        )
        if output_file.is_file() and output_file.stat().st_size > 0:
            print(f"[+] Success: Decompiled code written to: {output_file}")
            return str(output_file)
        else:
            print(f"[-] Decompilation did not create output file. Headless stderr:\n{proc.stderr}")
            if proc.stdout:
                print(f"Headless stdout summary:\n{proc.stdout[-1500:]}")
            raise RuntimeError(f"Ghidra analyzeHeadless failed with code {proc.returncode}")
    finally:
        if temp_proj_dir.exists():
            shutil.rmtree(temp_proj_dir, ignore_errors=True)


def main():
    parser = argparse.ArgumentParser(
        description="NSA Ghidra Agent Skill Automation Helper"
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    # Status subcommand
    subparsers.add_parser("status", help="Inspect Ghidra installation and environment health")

    # Decompile subcommand
    decomp_parser = subparsers.add_parser("decompile", help="Headless decompile a binary to C")
    decomp_parser.add_argument("binary", help="Path to binary (ELF, PE, Mach-O)")
    decomp_parser.add_argument("-o", "--output", help="Output file path (default: <name>.decompiled.c)")
    decomp_parser.add_argument("--timeout", type=int, default=180, help="Max analysis timeout in seconds")

    args = parser.parse_args()

    if args.command == "status":
        info = check_status()
        print(json.dumps(info, indent=2))
    elif args.command == "decompile":
        run_headless_decompile(args.binary, args.output, args.timeout)


if __name__ == "__main__":
    main()
