#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams — make.fun bounty entry.

Premise: a short, simple DIY iced matcha latte recipe where every
ingredient is weighed in grams and the method covers whisking and
layering, finishing with one specific temperature tip.

The ratio is the whole recipe: 4g ceremonial matcha whisked into 60g
water at 75°C (a 1:15 concentrate that stays vivid, not bitter),
sweetened with 8g honey, then layered over 150g cold milk and 100g
ice. The 75°C ceiling matters because boiling water scorches
ceremonial-grade matcha, turning it bitter and dulling the green.

This program writes the entry text to ``entry.txt`` inside the
directory named by the ``MAKEFUN_OUTPUT_DIR`` environment variable
(falling back to ``/output``), then reads it back and verifies the
bytes match exactly, decode as UTF-8, and fall within the bounty
gate of 1-500 characters.
"""

import os
import sys

ENTRY = (
    "Sift 4g ceremonial matcha into a bowl. Whisk in 60g water at 75°C "
    "until smooth, frothy and lump-free, moving the whisk in a fast M "
    "shape for 20 seconds. Stir in 8g honey until dissolved. Fill a "
    "tall glass with 100g ice, then pour in 150g cold milk. Slowly "
    "pour the matcha over the back of a spoon held just above the milk "
    "so it layers cleanly on top. Stir before drinking. Tip: keep the "
    "water at 75°C, never boiling — hotter water makes ceremonial "
    "matcha bitter and dulls its green colour."
)

MIN_CHARS = 1
MAX_CHARS = 500


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")

    expected = ENTRY.encode("utf-8")
    with open(entry_path, "wb") as fh:
        fh.write(expected)

    with open(entry_path, "rb") as fh:
        written = fh.read()

    if written != expected:
        print("error: entry.txt bytes do not match the entry text",
              file=sys.stderr)
        return 1

    text = written.decode("utf-8")  # raises if not valid UTF-8
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        print(f"error: entry is {len(text)} characters, "
              f"gate is {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if text != text.strip() or not text.strip():
        print("error: entry must not be blank or padded with whitespace",
              file=sys.stderr)
        return 1

    print(f"entry.txt written: {len(text)} characters, "
          f"{len(written)} bytes, UTF-8 verified")
    return 0


if __name__ == "__main__":
    sys.exit(main())
