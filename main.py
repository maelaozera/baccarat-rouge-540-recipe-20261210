#!/usr/bin/env python3
"""Write the Baccarat Rouge 540 inspired-by home recipe to /output/entry.txt."""

import os

RECIPE = (
    "Baccarat Rouge 540 at home — an inspired-by amber-floral blend.\n"
    "You need: a 30 ml amber glass spray bottle, perfumer's alcohol, a pipette, "
    "and aroma materials from any online perfumery supplier: saffron tincture 3%, "
    "jasmine absolute, ambroxan 10%, amberwood, ambergris accord, fir balsam, "
    "cedarwood, ethyl maltol 10% (sugar-cane sweetness), oakmoss 10%.\n"
    "Blend the concentrate in drops, base first: ambroxan 20, amberwood 12, "
    "cedarwood 8, fir balsam 10, oakmoss 4; then the heart: ambergris accord 8, "
    "jasmine 10; last the top: saffron tincture 10, ethyl maltol 8. Swirl gently.\n"
    "Top up with perfumer's alcohol to 25 ml (about 18% — eau de parfum strength) "
    "and macerate 4 weeks in a cool, dark cupboard, shaking every few days.\n"
    "Ready when a test spray smells smooth and round, not sharp — the saffron edge "
    "softens and the amber turns sweet. Wear 2 sprays on pulse points, never rub; "
    "store upright away from heat and light; keeps about a year."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)
    # Report only the size, never the recipe text itself.
    print(f"Wrote /output/entry.txt ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
