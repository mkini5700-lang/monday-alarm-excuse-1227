#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Emit one Monday-morning excuse line (160 characters maximum).

Monday is a creature that literally ate the alarm; the trapped
snooze button then delivers the punchline by knocking from inside
for nine more minutes -- the real snooze interval, which is why
the last words land. Winner of a 12-variant blind tournament
against diner-menu Mondays, missing-person reports for the alarm,
and ten other angles; see TOURNAMENT.md. Final line: 123 chars.

Output contract (harness program/v1): the line goes to entry.txt
inside $MAKEFUN_OUTPUT_DIR, falling back to $OUTPUT_DIR, then
/output, written fresh with mode 0644 so the grader can read it
regardless of umask. The line is also printed to stdout.
Standard library only, no network, no input, deterministic.
"""

import os
import re
import sys
from pathlib import Path

EXCUSE = (
    "Sorry I'm late: Monday swallowed my alarm whole, and the snooze "
    "button is still knocking from inside for nine more minutes."
)

MAX_CHARS = 160
FORBIDDEN = re.compile(r"https?://|www\.|@\w", re.IGNORECASE)


def validate(line: str) -> None:
    """Raise ValueError unless line is a legal one-line entry."""
    if line != line.strip() or not line:
        raise ValueError("entry must be non-empty with no surrounding space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, limit is {MAX_CHARS}")
    if FORBIDDEN.search(line):
        raise ValueError("entry must not contain links or handles")


def resolve_output_dir(env: dict) -> Path:
    """MAKEFUN_OUTPUT_DIR wins, then OUTPUT_DIR, then /output."""
    for key in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        chosen = env.get(key, "").strip()
        if chosen:
            return Path(chosen).expanduser()
    return Path("/output")


def main() -> int:
    try:
        validate(EXCUSE)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    destination = resolve_output_dir(os.environ)
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    target.chmod(0o644)
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
