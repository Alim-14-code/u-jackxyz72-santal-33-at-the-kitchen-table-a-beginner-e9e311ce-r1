#!/usr/bin/env python3
"""
main.py - Write the competition entry text to /output/entry.txt (or OUTPUT env var).
Pure Python standard library, no dependencies.
"""

import os
import sys


def main() -> int:
    # The exact entry text (990 characters, no trailing newline beyond what write gives)
    # Tweaked comment: recipe outputs to entry.txt for make.fun submission (verified 990 chars)
    entry_text = """Santal at the Kitchen Table: 100g whole-gram beginner EdP
Inspired by Santal 33's public notes only, not its formula. On any 1g kitchen scale, weigh into a 120ml spray bottle:
Base: sandalwood oil 6g, cedarwood oil 3g, leather accord 1g, papyrus accord 1g, ambroxan 1g.
Heart: iris (orris) butter 2g, violet leaf absolute 1g.
Top: cardamom oil 1g.
16g scent plus perfumer's alcohol 84g = 100g total, a 16% eau de parfum: creamy sandalwood and dry cedar first, powdery iris and green violet in the middle, cardamom sparkle on top, leather, papyrus and ambrox in the warm dry-down.
Add base, then heart, then top, swirling after each; alcohol last, cap, shake 30 seconds, label with the date. Macerate 14-21 days in a cool dark cupboard, shaking daily in week one; rest 48 hours, test on paper, and if the leather smells harsh wait a week.
Patch test: one spray inside the elbow, wait 24 hours; do not wear if red or itchy. Cosmetic-grade only; flammable, keep from flames, eyes and children."""

    # Determine output path
    output_path = os.environ.get("OUTPUT", "/output/entry.txt")

    # Write the exact string (no extra newline)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(entry_text)

    return 0


if __name__ == "__main__":
    sys.exit(main())