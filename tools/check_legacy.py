#!/usr/bin/env python3
"""Reject retired Y++ syntax in YMStudio sources before compilation."""
from __future__ import annotations
import re
import sys
from pathlib import Path

RULES = (
    ("legacy Y_ identifier", re.compile(r"\bY_[A-Za-z_]\w*")),
    ("retired writescrn output", re.compile(r"\bwritescrn\b")),
    ("retired errstate output", re.compile(r"\berrstate\b")),
    ("retired void keyword; use funemp", re.compile(r"\bvoid\b")),
    ("retired Adequit import; use !#libinc with .hlypp", re.compile(r"!#adeq|\.yaq\b")),
)

def find_legacy(paths: list[str]) -> list[str]:
    errors: list[str] = []
    for raw_path in paths:
        path = Path(raw_path)
        if not path.is_file():
            continue
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            for message, pattern in RULES:
                if pattern.search(line):
                    errors.append(f"{path}:{line_number}: error: {message}")
    return errors

def main() -> int:
    paths = sys.argv[1:]
    if not paths:
        print("usage: check_legacy.py <source> [source ...]", file=sys.stderr)
        return 2
    errors = find_legacy(paths)
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print("YMStudio legacy syntax check passed.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
