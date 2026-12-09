#!/usr/bin/env python3
"""Write the Madam Moiselle DIY perfume recipe to /output/entry.txt.

Standard library only. Deterministic: the same bytes on every run.
The recipe is an original "inspired by" recreation built from the
perfume's public notes (top / heart / base), with proportions,
maceration steps and a safety note. The length guard below mirrors
the competition gate (1-280 characters) so a bad edit fails loudly
here instead of silently failing the gate.
"""

import os

RECIPE = (
    "DIY Madam Moiselle: 30ml alcohol. "
    "Top: 6 drops orange, 4 mandarin, 3 bergamot, 2 orange blossom. "
    "Heart: 4 Turkish rose, 3 jasmine, 2 ylang ylang, 2 mimosa. "
    "Base: 3 patchouli, 3 white musk, 2 vanilla, 2 vetiver, 1 tonka, 1 opoponax. "
    "Rest 4 weeks, shake weekly. Patch-test first."
)


def main() -> None:
    text = RECIPE
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"recipe is {len(text)} chars, gate needs 1-280")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
