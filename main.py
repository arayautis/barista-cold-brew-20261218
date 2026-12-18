#!/usr/bin/env python3
"""The 3-Minute Barista Cold Brew Concentrate Formula.

Writes one cold brew concentrate recipe (at most 180 characters) to
/output/entry.txt: exact grams, a grind cue, a steep time, a dilution
ratio, and the one pro secret that keeps bitterness out of the cup.
"""

import os

# 1:8 concentrate, diluted 1:2 to drink (100g concentrate + 200g water
# or ice per glass). The secret is the strain: squeezing the grounds
# forces bitter, muddy fines through the filter, so let it drip free.
RECIPE = (
    "80g coarse coffee (sea-salt grind)+640g cold filtered water (1:8) "
    "in jar. Stir 30s, lid, steep 16h. Strain, never squeeze grounds: "
    "bitterness lives there. Dilute 1:2 over ice."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
