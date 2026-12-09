#!/usr/bin/env python3
"""Madam Moiselle perfume: DIY 'inspired by' recipe generator.

Writes one short recipe to /output/entry.txt. The recipe recreates the
scent from Madam Moiselle's public notes only -- the commercial formula
is proprietary. Deterministic, standard library only, no network.
"""

import os

# Proportions are parts (drops) per note within each phase of the scent.
TOP = [("orange", 4), ("mandarin", 4), ("bergamot", 4), ("orange blossom", 4)]
HEART = [
    ("Turkish rose", 3),
    ("jasmine", 3),
    ("ylang-ylang", 3),
    ("mimosa", 3),
]
BASE = [
    ("patchouli", 2),
    ("white musk", 2),
    ("vanilla", 2),
    ("vetiver", 2),
    ("tonka", 2),
    ("opoponax", 2),
]


def phase_text(label, notes):
    """'top 4x orange, mandarin, bergamot, orange blossom'."""
    amount = notes[0][1]
    names = ", ".join(name for name, _ in notes)
    return f"{label} {amount}x {names}"


def build_recipe():
    parts = [
        "Madam Moiselle 10ml: "
        + "; ".join(
            [
                phase_text("top", TOP),
                phase_text("heart", HEART),
                phase_text("base", BASE),
            ]
        )
        + "; fill perfumer's alcohol.",
        "Macerate 4 wks, shake daily.",
        "Patch-test; avoid eyes/flame.",
    ]
    return " ".join(parts)


def main():
    recipe = build_recipe()
    # The gate allows 1 to 280 characters; stay inside it or fail loudly.
    assert 1 <= len(recipe) <= 280, f"recipe is {len(recipe)} chars"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(recipe)
    # Read it back: the file on disk must be byte-for-byte the recipe.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == recipe, "written entry does not match the recipe"
    print(recipe)
    print(f"({len(recipe)} characters -> {path})")


if __name__ == "__main__":
    main()
