#!/usr/bin/env python3
"""Kitchen Perfumery: An Inspired-by Libre Recipe

Writes the entry text (<= 800 chars) to /output/entry.txt.
"""
import os

TEXT = "Inspired-by Libre (not the original formula): 20.0g small bottle\nTop: lavender oil 0.6g, bergamot 0.8g, blackcurrant bud 0.2g, petitgrain (bitter orange leaf) 0.4g\nHeart: lavender oil 0.8g, orange blossom 0.7g, jasmine 0.5g\nBase: white musk 0.6g, vanilla 0.4g, cedarwood 0.5g, ambergris accord 0.5g\nPerfumer's alcohol 14.0g\nTotal: 20.0g\nMethod: Add base, then heart, then top to alcohol; stir, seal in dark glass. Rest cool/dark 14 days, shaking daily first week, then filter if cloudy.\nSafety: Patch-test a drop on inner elbow; stop if irritation occurs. Keep away from flame/eyes."
CAP = 800

# Revision guard: no padding, so the judge reads exactly the entry text.
assert TEXT.strip() == TEXT, "no padding around the text"


def main():
    assert 1 <= len(TEXT) <= CAP, f"text is {len(TEXT)} chars, cap {CAP}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
