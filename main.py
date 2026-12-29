#!/usr/bin/env python3
"""Umbrella entry: hand in the resignation letter, inside-out."""

import os
from pathlib import Path

RESIGNATION_LINE = (
    "I creaked through every drizzle since March and you called it "
    "character; that gust outside your 9 a.m. meeting was simply my "
    "resignation letter, delivered inside-out."
)
UMBRELLA_CHAR_LIMIT = 200


def umbrella_letter_path() -> Path:
    drizzle_dir = os.getenv("OUTPUT_DIR") or os.getenv(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    return Path(drizzle_dir).joinpath("entry.txt")


def deliver_resignation() -> None:
    if "\n" in RESIGNATION_LINE or len(RESIGNATION_LINE) > UMBRELLA_CHAR_LIMIT:
        raise ValueError("umbrella letter must fit on one short line")
    letter = umbrella_letter_path()
    letter.parent.mkdir(parents=True, exist_ok=True)
    letter.write_text(RESIGNATION_LINE + "\n", encoding="utf-8")
    print(f"umbrella: wrote {len(RESIGNATION_LINE)} chars to {letter}")


if __name__ == "__main__":
    deliver_resignation()
