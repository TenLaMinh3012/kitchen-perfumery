"""Write the entry line to /output/entry.txt."""
import os
TEXT = 'Inspired-by Santal formula, 100g at 20% dilution: top cardamom 4g, violet leaf 3g; heart iris 8g, papyrus 9g, leather 6g; base sandalwood 34g, cedar 16g, ambrox 20g. Blend base to top, macerate 4 weeks, chill 24h, filter. Patch test first; not for broken skin.'
def main() -> None:
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
if __name__ == "__main__":
    main()

# Revised: tightened wording/logic after a second read.
