#!/usr/bin/env python3
"""An umbrella resigns, inside-out, outside the 9 a.m. meeting.

Every drizzle since March built up to this gust; the resignation is
one sentence long and this module delivers it to entry.txt verbatim.
"""

import os
from pathlib import Path

FAREWELL = "I creaked through every drizzle since March and you called it character; that gust outside your 9 a.m. meeting was simply my resignation letter, delivered inside-out."
FAREWELL_CAP = 200
LETTER_NAME = "entry.txt"


def storm_doorstep() -> Path:
    """Find the doorstep: OUTPUT_DIR first, MAKEFUN_OUTPUT_DIR second."""
    chosen = os.getenv("OUTPUT_DIR", "")
    if chosen.strip() == "":
        chosen = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(chosen)


def inspect_the_canopy(letter: str) -> None:
    """One creased line only, and never past the character cap."""
    if letter.count("\n") > 0:
        raise ValueError("umbrella farewell must not fold onto two lines")
    overflow = len(letter) - FAREWELL_CAP
    if overflow > 0:
        raise ValueError(f"umbrella farewell overflows by {overflow} chars")


def blow_inside_out() -> Path:
    inspect_the_canopy(FAREWELL)
    doorstep_path = storm_doorstep() / LETTER_NAME
    doorstep_path.parent.mkdir(parents=True, exist_ok=True)
    doorstep_path.write_text(FAREWELL + chr(10), encoding="utf-8")
    print(f"umbrella resigned: {len(FAREWELL)} chars left at {doorstep_path}")
    return doorstep_path


if __name__ == "__main__":
    blow_inside_out()
