"""Vibe Check entry for make.fun u-pucuys-vibe-check-d15fe71b.

Writes one line (1 to 199 characters, a single sentence) naming the vibe
this codebase gives off, to /output/entry.txt. Falls back to ./entry.txt
when /output is not writable, so the same program runs anywhere.
Standard library only, deterministic: every run writes the same bytes.
"""

import os
import sys

# Draft lines considered for the entry. Each one names a concrete habit,
# file, or naming scar, because the judge rewards specificity over mood.
CANDIDATES = [
    "My codebase gives off 'the 4,000-line utils.py from 2021 still runs checkout, and we all just pretend we meant to split it next sprint' energy.",
    "Our repo feels like a shared fridge where helpers.py holds three generations of date parsers and nobody will throw out the one named parse_date_old2.",
    "This codebase has the vibe of a house where every light switch is labelled do not touch, especially the 900-line handler everyone copies instead of importing.",
    "My codebase gives off final_v2_REAL.py energy, where nobody imports the 900-line handler, they copy it, tweak one if, and mock everything until the tests mostly pass the mocks.",
    "Living here feels like defusing a bomb made of config flags, because flipping USE_NEW_FLOW off breaks billing, search, and one cron job nobody owns.",
    "Our codebase gives off haunted Airbnb vibes, since data2, helper, and tmp_final all look lived-in and nobody can say which room checkout actually sleeps in.",
    "This repo hums with 'it works on the one staging box with the hand-edited .env' energy, and the README still swears setup takes five minutes.",
    "My codebase feels like a family group chat where utils.py answers everything, three TODOs from 2021 still get replies, and deleting dead code feels like evicting a relative.",
]

FINAL = CANDIDATES[3]


def check(line):
    """Hold the line to the gate: text, one line, 1 to 199 characters."""
    if not isinstance(line, str) or not line.strip():
        raise ValueError("entry must be non-empty text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 199:
        raise ValueError("entry must be 1 to 199 characters, got %d" % len(line))
    if not line.endswith("."):
        raise ValueError("entry must be one sentence ending in a full stop")
    return line


def write_entry(line):
    """Write the line to /output/entry.txt, else ./entry.txt."""
    data = line.encode("utf-8")
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "wb") as handle:
            handle.write(data)
        return "/output/entry.txt"
    except OSError:
        with open("entry.txt", "wb") as handle:
            handle.write(data)
        return "entry.txt"


def main():
    for candidate in CANDIDATES:
        check(candidate)
    line = check(FINAL)
    path = write_entry(line)
    print("wrote %s (%d characters)" % (path, len(line)))
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
