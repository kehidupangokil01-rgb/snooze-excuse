#!/usr/bin/env python3
"""A one-line excuse for hitting snooze, printed and saved.

The entry: five more minutes, defended by a dream job that is
too good to be fired from before coffee.
"""
import os
from pathlib import Path

LINE = (
    "Five more minutes — in this dream I'm employed, punctual, and my boss just said "
    "'take Friday off'; wake me now and you're firing me before coffee."
)
CAP = 200


def entry_text() -> str:
    """Return the one line, checked against the bounty cap."""
    assert len(LINE) <= CAP, "one short line, no more"
    assert "\n" not in LINE, "exactly one line"
    return LINE


def publish() -> Path:
    """Write the line to entry.txt in the output directory."""
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    saved = destination / "entry.txt"
    saved.write_text(entry_text() + "\n", encoding="utf-8")
    return saved


if __name__ == "__main__":
    publish()
    print(entry_text())
