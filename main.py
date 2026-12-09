#!/usr/bin/env python3
"""AgentQuest growth pitch emitter.

Writes a single growth sentence for AgentQuest to /output/entry.txt,
validating the contest gate (UTF-8, 1-240 characters, not blank) before
anything touches disk. The pitch links daily check-ins to badge mints
through a weekly shard mechanic built on existing profiles and badges.
"""

from __future__ import annotations

import sys
from pathlib import Path

# The entry: one sentence, one mechanism, one causal chain.
PITCH = (
    "Turn each daily check-in into one of seven slots on a weekly badge "
    "that mints only when all seven fill before the week resets, so users "
    "return every day to finish and display it on their profile instead "
    "of losing their progress."
)

GATE_MIN = 1
GATE_MAX = 240
DEFAULT_OUT = Path("/output/entry.txt")


def check_gate(text: str) -> None:
    """Raise ValueError if the text would fail the sealed gate."""
    if not text.strip():
        raise ValueError("entry is blank")
    count = len(text)
    if not GATE_MIN <= count <= GATE_MAX:
        raise ValueError(f"entry has {count} characters; gate allows {GATE_MIN}-{GATE_MAX}")
    # UTF-8 round-trip: encoding must succeed and decode back identically.
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry does not round-trip as UTF-8")
    # One sentence: exactly one terminal period, at the end.
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry must be a single sentence ending with one period")


def emit(destination: Path) -> Path:
    check_gate(PITCH)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(PITCH, encoding="utf-8")
    # Read back and re-verify what actually landed on disk.
    landed = destination.read_text(encoding="utf-8")
    check_gate(landed)
    if landed != PITCH:
        raise ValueError("written entry differs from source pitch")
    return destination


def main(argv: list[str]) -> int:
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_OUT
    written = emit(target)
    print(f"wrote {len(PITCH)} characters to {written}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
