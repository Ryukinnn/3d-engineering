#!/usr/bin/env python3
"""Run bundled Ryu Blender tools in a controlled background Blender process."""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Sequence

ROOT = Path(__file__).resolve().parents[2]
TOOLS_DIR = ROOT / "tools" / "blender"
TOOLS = {
    "scene_report": TOOLS_DIR / "scene_report.py",
    "asset_qa": TOOLS_DIR / "asset_qa.py",
    "render_preview": TOOLS_DIR / "render_preview.py",
}
SENTINEL = "RYU_REPORT_JSON="


def find_blender(explicit: str | None = None) -> str | None:
    candidate = explicit or os.environ.get("BLENDER_EXE")
    if candidate:
        path = Path(candidate).expanduser()
        if path.is_file():
            return str(path.resolve())
        return shutil.which(candidate)
    return shutil.which("blender") or shutil.which("Blender")


def parse_args(argv: Sequence[str]) -> tuple[argparse.Namespace, list[str]]:
    parser = argparse.ArgumentParser(
        description="Run a bundled Blender helper. Put helper-specific options after --."
    )
    parser.add_argument("--blender", help="Explicit Blender executable; overrides BLENDER_EXE/PATH")
    parser.add_argument("--blend", help="Saved .blend file to open; omit to use Blender's startup scene")
    parser.add_argument("--tool", choices=sorted(TOOLS), help="Bundled helper to run")
    parser.add_argument("--list", action="store_true", help="List bundled tools without requiring Blender")
    parser.add_argument("--which", action="store_true", help="Print the resolved Blender executable")
    parser.add_argument("--version", action="store_true", help="Print the detected Blender version")
    parser.add_argument("--timeout", type=int, default=1800, help="Process timeout in seconds (default: 1800)")
    parser.add_argument("--require-pass", action="store_true", help="Return non-zero if a helper report is not pass")
    known, remainder = parser.parse_known_args(list(argv))
    if remainder and remainder[0] == "--":
        remainder = remainder[1:]
    elif remainder:
        parser.error("Helper-specific arguments must follow --")
    return known, remainder


def emit_report(output: str) -> dict | None:
    for line in output.splitlines():
        marker = line.find(SENTINEL)
        if marker >= 0:
            payload = line[marker + len(SENTINEL):].strip()
            try:
                return json.loads(payload)
            except json.JSONDecodeError:
                return {"status": "invalid_report", "raw": payload}
    return None


def main(argv: Sequence[str] | None = None) -> int:
    args, helper_args = parse_args(sys.argv[1:] if argv is None else argv)
    if args.list:
        print("Bundled Blender helpers:")
        for name, path in TOOLS.items():
            print(f"  {name:16} {path.relative_to(ROOT)}")
        return 0

    blender = find_blender(args.blender)
    if args.which:
        print(blender or "Blender executable not found (set BLENDER_EXE or add blender to PATH)")
        return 0 if blender else 1
    if not blender:
        print("ERROR: Blender not found. Set BLENDER_EXE or add blender to PATH.", file=sys.stderr)
        return 2
    if args.version:
        completed = subprocess.run([blender, "--version"], text=True, capture_output=True, check=False)
        print((completed.stdout or completed.stderr).strip())
        return completed.returncode
    if not args.tool:
        print("ERROR: --tool is required unless --list, --which, or --version is used.", file=sys.stderr)
        return 2
    if args.timeout < 1:
        print("ERROR: --timeout must be positive.", file=sys.stderr)
        return 2

    tool_script = TOOLS[args.tool]
    if not tool_script.is_file():
        print(f"ERROR: Bundled tool script is missing: {tool_script}", file=sys.stderr)
        return 2

    command = [blender, "--background"]
    if args.blend:
        blend_file = Path(args.blend).expanduser()
        if not blend_file.is_file():
            print(f"ERROR: .blend file not found: {blend_file}", file=sys.stderr)
            return 2
        command.append(str(blend_file.resolve()))
    command.extend(["--python", str(tool_script), "--", *helper_args])
    print("Running:", " ".join(repr(part) for part in command))
    try:
        completed = subprocess.run(
            command,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
            timeout=args.timeout,
        )
    except subprocess.TimeoutExpired as exc:
        print(f"ERROR: Blender timed out after {args.timeout}s.", file=sys.stderr)
        if exc.stdout:
            print(exc.stdout if isinstance(exc.stdout, str) else exc.stdout.decode(errors="replace"))
        return 124
    except OSError as exc:
        print(f"ERROR: Could not start Blender: {exc}", file=sys.stderr)
        return 2

    if completed.stdout:
        print(completed.stdout, end="" if completed.stdout.endswith("\n") else "\n")
    report = emit_report(completed.stdout or "")
    if report is not None:
        print("\nRyu helper report:")
        print(json.dumps(report, indent=2, ensure_ascii=False))
        if args.require_pass and report.get("status") != "pass":
            return 3
    elif args.require_pass:
        print("ERROR: Helper did not emit a structured report.", file=sys.stderr)
        return 3
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main())
