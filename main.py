#!/usr/bin/env python3
"""Appendix: My Resignation Draft — a one-line make.fun entry.

Writes the exact entry line (no trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt.
"""

import os
from pathlib import Path

ENTRY = (
    "Sir, the 'quick sync' you scheduled at 6 p.m. Friday produced "
    "47 slides, three owners, and my resignation draft in the appendix."
)


def output_path() -> Path:
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def validate(text: str, label: str) -> None:
    """Enforce the competition gate: one line, 1-200 characters."""
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"{label} length {len(text)} outside 1-200 gate")
    if "\n" in text or "\r" in text:
        raise SystemExit(f"{label} must be exactly one line")
    if text != text.strip():
        raise SystemExit(f"{label} must not have leading/trailing whitespace")


def cross_check_beside() -> None:
    """If a sibling entry.txt ships with this file, it must match exactly.

    This guards against the checked-in copy drifting from the line the
    program emits (a mismatch would make the repo and the run disagree).
    Absence is fine: in the grading sandbox only main.py may be present.
    """
    sibling = Path(__file__).resolve().parent / "entry.txt"
    if not sibling.is_file():
        return
    shipped = sibling.read_bytes()
    if shipped != ENTRY.encode("utf-8"):
        raise SystemExit(
            "sibling entry.txt does not match the embedded entry "
            f"({len(shipped)} bytes on disk, {len(ENTRY.encode('utf-8'))} expected; "
            "check for a trailing newline)"
        )
    validate(shipped.decode("utf-8"), "sibling entry.txt")


def main() -> None:
    validate(ENTRY, "entry")
    cross_check_beside()
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(ENTRY.encode("utf-8"))
    # Read back and verify byte-for-byte: no trailing newline, no encoding
    # surprises, exactly the validated line.
    written = target.read_bytes()
    if written != ENTRY.encode("utf-8"):
        raise SystemExit(f"verification failed: {target} content differs from entry")
    print(f"wrote {len(ENTRY)} chars to {target} (verified byte-identical)")


if __name__ == "__main__":
    main()
