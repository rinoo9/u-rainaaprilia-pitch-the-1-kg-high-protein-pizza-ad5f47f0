#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza — make.fun bounty entry.

Writes one short pitch to /output/entry.txt: what goes into a 1 kg
high-protein pizza, how a whole kilo still lands a high protein count,
and why it is worth baking. Deterministic: the same text every run.
"""

import os

ENTRY_NAME = "u-rainaaprilia-pitch-the-1-kg-high-protein-pizza-ad5f47f0"

PITCH = (
    "One kilo of pizza, 140 grams of protein, zero compromise. "
    "The dough is 250g high-protein flour folded with 150g Greek yoghurt "
    "-- soft, chewy, no kneading marathon. "
    "On top: 200g sliced chicken breast, 100g low-fat mozzarella, "
    "100g cottage cheese, and rich tomato sauce with garlic and oregano. "
    "Fifteen minutes at 220°C in a home oven and it comes out golden and "
    "bubbling, slicing like a dream: every slice carries the protein of a "
    "gym shake with the joy of a Friday-night pizza. "
    "Bake it tonight -- your macros will thank you."
)

MAX_ENTRY_CHARS = 600


def build_entry() -> str:
    """Return the pitch, enforcing the gate of 1-600 characters."""
    if not 1 <= len(PITCH) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(PITCH)} chars, outside the 1-{MAX_ENTRY_CHARS} gate"
        )
    if not PITCH.strip():
        raise ValueError("entry is only white space")
    return PITCH


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry() + "\n")


if __name__ == "__main__":
    main()
