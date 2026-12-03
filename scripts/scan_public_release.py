#!/usr/bin/env python3
"""Fail on common credential, identifier, and private-path patterns."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", ".venv", "venv", "__pycache__"}
TEXT_SUFFIXES = {".md", ".txt", ".json", ".py", ".yml", ".yaml", ".cff", ""}

PATTERNS = {
    "openai_key": re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{16,}\b"),
    "github_token": re.compile(r"\b(?:ghp|github_pat)_[A-Za-z0-9_]{16,}\b"),
    "bearer": re.compile(r"\bBearer\s+[A-Za-z0-9._~-]{12,}", re.I),
    "email": re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I),
    "api_response_id": re.compile(r"\bresp_[A-Za-z0-9_-]+\b"),
    "request_id": re.compile(r"\breq_[A-Za-z0-9_-]+\b"),
    "chatgpt_private_url": re.compile(r"https://chatgpt\.com/(?:c|share|library)/", re.I),
    "drive_url": re.compile(r"https://drive\.google\.com/", re.I),
    "absolute_home_path": re.compile(r"(?:/home/|/Users/|/workspace/|[A-Z]:\\Users\\)", re.I),
}

ALLOWLIST = {
    "SECURITY.md": {"email"},
    "scripts/scan_public_release.py": set(PATTERNS),
}


def main() -> int:
    findings: list[tuple[str, str, int]] = []

    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        rel = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding="utf-8")
        allowed = ALLOWLIST.get(rel, set())
        for name, pattern in PATTERNS.items():
            if name in allowed:
                continue
            for match in pattern.finditer(text):
                line = text.count("\n", 0, match.start()) + 1
                findings.append((rel, name, line))

    if findings:
        for rel, name, line in findings:
            print(f"{rel}:{line}: {name}")
        return 1

    print("PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

