"""Kitchen Perfumery entry: one DIY perfume recipe in grams.

Fresh-citrus 30 g batch: 6.0 g fragrance oils (20%) in 24.0 g
perfumer's alcohol (80%); lemon/mint top, grapefruit/ginger heart,
cedarwood/sandalwood/incense base. Writes the recipe text to
/output/entry.txt and prints it exactly, nothing else.
"""

import os

ENTRY = """Bleu Kitchen perfume, fresh citrus 30 g
Top: lemon 1.6 g, mint 0.5 g. Heart: grapefruit 1.3 g, ginger 0.6 g. Base: cedarwood 1.0 g, sandalwood 0.8 g, incense 0.2 g. Oils total 6.0 g (20%); perfumer's alcohol 24.0 g (80%).
1) Put a 50 ml glass bottle on a 0.1 g scale. Weigh in the base oils first, then grapefruit and ginger, then lemon and mint last so the bright top stays fresh. 2) Swirl 1 minute until clear. 3) Add the alcohol slowly, cap tight, shake 30 seconds, label with the date. Rest 14 days in a dark, cool cupboard; shake daily for week one, then leave still. 4) Filter into a spray bottle through a coffee filter.
Safety: patch-test 1 spray of the finished, alcohol-diluted perfume on your inner forearm; wait 24 hours, wash off if it itches or reddens. Keep from eyes and flames."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
