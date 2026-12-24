"""Write the entry text to /output/entry.txt.

Kitchen perfumery version of an inspired-by Santal blend, written
by grams so a beginner can scale it with a cheap kitchen scale.
The concentrate is built top/heart/base, then diluted and rested.
"""

import os

# Structure: cardamom and violet leaf open bright, iris/papyrus/leather
# form the dry heart, and sandalwood/cedar/ambrox carry the long base.
# Maceration is where the edges soften, so do not judge it on day one.
TEXT = (
    "Inspired-by Santal formula, 100g at 20% dilution: "
    "top cardamom 4g, violet leaf 3g; "
    "heart iris 8g, papyrus 9g, leather 6g; "
    "base sandalwood 34g, cedar 16g, ambrox 20g. "
    "Blend base to top, label and date the bottle, macerate 4 weeks, chill 24h, then filter. "
    "Patch test first; never apply to broken skin."
)


def main() -> None:
    """Validate the text length, then write it to the output file."""
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
