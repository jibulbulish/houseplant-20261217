# SPDX-License-Identifier: MIT
"""Houseplant's One-Line Complaint: one text, at most 160 characters.

The angle: brittle dignity curdling into betrayal. A week of neglect
gave the plant time to bond with the dust and plan its exit -- the
neighbor's hose is the punchline and the threat.
"""
import os
from pathlib import Path

TEXT = (
    "Day 7 without water: I've named the dust, the dust has named me, "
    "and we're both leaving you for the neighbor's hose. Bye."
)


def main():
    # Form guard: the brief wants exactly one text-message line, so
    # reject anything empty, multi-line, or over the 160-char cap
    # before it ever reaches the judge.
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    assert "\n" not in TEXT and TEXT.strip()
    # Voice guard: the joke needs the plant's timeline ("Day 7") and
    # its exit plan (the neighbor's hose) to land as one message.
    assert TEXT.startswith("Day 7") and "hose" in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
