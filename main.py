#!/usr/bin/env python3
"""Write the Madam Moiselle DIY perfume recipe to /output/entry.txt.

Deterministic: the same recipe bytes on every run. Standard library only.
"""

import os

RECIPE = (
    "DIY Madam Moiselle: 30ml vodka. 6 orange, 4 mandarin, 3 bergamot, "
    "2 orange blossom, 4 Turkish rose, 3 jasmine, 2 ylang ylang, 2 mimosa, "
    "3 patchouli, 3 white musk, 2 vanilla, 2 vetiver, 1 tonka, 1 opoponax. "
    "Rest 4wk dark, shake weekly, strain, bottle. "
    "Patch-test; bergamot: no sun."
)


def main() -> None:
    # Gate: the entry must be 1-280 UTF-8 characters.
    assert 1 <= len(RECIPE) <= 280, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
