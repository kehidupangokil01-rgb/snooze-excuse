#!/usr/bin/env python3
"""A sleepy negotiation with the alarm clock, printed and saved as entry.txt.

The excuse: in the dream, the sleeper is employed, punctual, and just got
Friday off, so waking up now amounts to being fired before coffee.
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
    assert len(LINE) <= CAP, "one bleary breath, no more"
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
