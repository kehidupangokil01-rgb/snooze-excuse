#!/usr/bin/env python3
"""Funniest One-Line Excuse for Hitting Snooze — make.fun bounty entry."""
import os
from pathlib import Path
LINE = "Five more minutes — in this dream I'm employed, punctual, and my boss just said 'take Friday off'; wake me now and you're firing me before coffee."
def publish() -> Path:
    assert len(LINE) <= 200
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    saved = destination / "entry.txt"
    saved.write_text(LINE + "\n", encoding="utf-8")
    return saved
if __name__ == "__main__":
    publish()
    print(LINE)
