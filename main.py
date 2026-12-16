"""Kitchen Perfumery entry: one DIY perfume recipe in grams.

Balanced 30 g batch: 6.0 g fragrance oils (20%) in 24.0 g perfumer's
alcohol (80%). Writes the recipe text to /output/entry.txt and prints it.
"""

import os

ENTRY = """Bleu Kitchen perfume, 30 g
Top: lemon 1.4 g, mint 0.4 g. Heart: grapefruit 1.2 g, ginger 0.7 g. Base: cedarwood 1.1 g, sandalwood 0.9 g, incense 0.3 g. Fragrance oils total 6.0 g; perfumer's alcohol 24.0 g.
1) Weigh the oils into a clean glass bottle on a 0.1 g scale. 2) Swirl 1 minute, then add the alcohol slowly and cap. 3) Shake 30 seconds. Rest 14 days in a dark, cool cupboard, shaking once a day for the first week.
Safety: patch-test 1 drop of the finished perfume on your inner elbow and wait 24 hours; stop if it itches or reddens. Keep away from eyes and flames."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
