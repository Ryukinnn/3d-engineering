#!/usr/bin/env python3
"""Delegate to the single canonical RyuAnimation v1.5 task watchdog."""
from __future__ import annotations
import subprocess
import sys
from pathlib import Path


def main() -> int:
    here = Path(__file__).resolve()
    skills_root = here.parents[2]
    canonical = skills_root / "ryu-animation" / "scripts" / "ryu_task_watchdog.py"
    if canonical.is_file() and canonical.resolve() != here:
        return subprocess.run([sys.executable, str(canonical), *sys.argv[1:]], check=False).returncode
    print(
        "ERROR: canonical RyuAnimation watchdog unavailable. Install all four skills from the repository; "
        "until then use checkpoint heartbeats and do not claim continuous monitoring is active.",
        file=sys.stderr,
    )
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
