#!/usr/bin/env python3
"""Write one kitchen-perfumery recipe inspired by Libre and La Vie Est Belle."""
import os

BATCH_G = 60.0
INGREDIENTS = {
    "lavender": 2.5, "mandarin": 1.5, "blackcurrant": 0.5,
    "petitgrain": 0.5, "pear": 1.0, "iris": 0.5, "jasmine": 1.5,
    "orange blossom": 1.5, "praline": 1.0, "vanilla": 1.5,
    "patchouli": 0.5, "tonka bean": 0.5, "musk": 1.0,
    "cedar": 0.5, "ambergris-style accord": 0.5,
    "perfumer's alcohol": 45.0,
}

TEXT = """Libre x La Vie Est Belle kitchen perfume, inspired-by 60g batch
Top: lavender oil 2.5g, mandarin 1.5g, blackcurrant 0.5g, petitgrain 0.5g, pear accord 1g.
Heart: iris 0.5g, jasmine 1.5g, orange blossom 1.5g (lavender carries through).
Base: praline accord 1g, vanilla 1.5g, patchouli 0.5g, tonka bean 0.5g, musk accord 1g, cedar 0.5g, ambergris-style accord 0.5g.
Plus perfumer's alcohol 45g (60g total). Need: 0.1-gram scale, dropper, glass bottle.
1. Weigh base into bottle; swirl 30 seconds.
2. Add heart, then top, weighing each and taring between adds; swirl.
3. Add alcohol, cap, shake 1 minute.
4. Macerate 14 days in a dark cupboard, shake daily; rest day 15.
5. Filter through coffee paper into a spray bottle.
Patch test on inner wrist, wait 24 hours; do not use if irritated."""

def main():
    total = round(sum(INGREDIENTS.values()), 2)
    assert total == BATCH_G, f"grams sum to {total}, not {BATCH_G}"
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    assert TEXT.strip()
    data = TEXT.encode("utf-8")
    assert 1 <= len(data.decode("utf-8")) <= 800
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(TEXT)
    print(f"wrote {path}: {len(TEXT)} chars, {total}g total")

if __name__ == "__main__":
    main()
