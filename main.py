#!/usr/bin/env python3
"""Luxury Vanilla Coffee Room Scent Recipe (make.fun).

Prints a short English room-scent recipe built from ordinary kitchen
ingredients, with exact measures and simple repeatable steps. The
recipe is a water-based simmer scent only: nothing is applied to
skin and no flammable solvent is used.

The entry gate accepts 1-800 characters, so the text is kept as one
constant and validated before it is printed and written to
/output/entry.txt. A future edit that breaks the length invariant
fails loudly instead of silently producing a malformed entry.
"""

from pathlib import Path

MAX_ENTRY_LENGTH = 800
OUTPUT_PATH = Path("/output/entry.txt")

ENTRY = """Velvet Espresso Vanilla — Room Scent
You need: 500 ml water, 3 tbsp coarsely ground coffee, 1 vanilla pod split lengthwise, seeds scraped in (or 2 tsp vanilla sugar), 1 tsp cocoa powder, 1 tsp dark brown sugar, a 2-cm strip of orange peel, and a pinch of salt. Halve everything for a small room.
1. Put everything in a small saucepan and stir.
2. Heat until steaming, then simmer on the lowest setting for 20 minutes; never let it boil. Top up with 100 ml hot water if it drops below half.
3. Turn off the heat and leave uncovered for 30 minutes. Reheat once later the same day, then discard.
Scent: dark espresso first, then warm vanilla cream, cocoa, caramel and a clean orange lift — like a quiet luxury hotel café. Room scent only: do not drink or apply to skin."""


def validate(entry: str) -> str:
    """Return ``entry`` unchanged if it satisfies the gate rules."""
    if not entry.strip():
        raise ValueError("entry must not be empty")
    if not 1 <= len(entry) <= MAX_ENTRY_LENGTH:
        raise ValueError(
            f"entry is {len(entry)} chars; gate is 1-{MAX_ENTRY_LENGTH}"
        )
    for required in ("500 ml water", "vanilla", "coffee", "Room scent only"):
        if required not in entry:
            raise ValueError(f"entry is missing required detail: {required}")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    print(entry)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
