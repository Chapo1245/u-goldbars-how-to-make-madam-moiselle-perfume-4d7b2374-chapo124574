#!/usr/bin/env python3
"""Write the Madam Moiselle DIY perfume recipe to /output/entry.txt.

Stdlib only, no network, deterministic: the same bytes on every run.
The recipe is a short at-home recreation from the public scent notes
(top orange, mandarin, bergamot, orange blossom; heart Turkish rose,
jasmine, ylang ylang, mimosa; base patchouli, white musk, vanilla,
vetiver, tonka, opoponax), with per-note drops, a maceration chain
and two safety warnings.
"""

import os

RECIPE = "Madam Moiselle: 30ml vodka. 6 orange, 4 mandarin, 3 bergamot, 2 orange blossom; 4 Turkish rose, 3 jasmine, 2 ylang ylang, 2 mimosa, drying to 3 patchouli, 3 white musk, 2 vanilla, 2 vetiver, 1 tonka, 1 opoponax. Age 4wk dark, shake weekly, strain. Patch-test; bergamot: no sun."


def main():
    # Gate: the entry must be 1-280 characters of non-whitespace text.
    assert 1 <= len(RECIPE.strip()) <= 280, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
