#!/usr/bin/env python3
"""Compatibility entry point matching replica-skill's reviews.py interface."""
from pathlib import Path
import sys
from reviews_analyzer import main
if __name__ == "__main__":
    args = sys.argv[1:]
    if "--themes" not in args:
        args += ["--themes", str(Path(__file__).with_name("themes.example.json"))]
    raise SystemExit(main(args))
