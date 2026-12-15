#!/usr/bin/env python3
"""Kitchen Perfumery: an inspired-by La Vie Est Belle recipe.

Deterministic, standard library only. Writes the entry text to
/output/entry.txt, falling back to ./entry.txt if /output is unwritable.
"""
import os

TEXT = """La Vie Est Belle, inspired-by — simple 30.0g homemade perfume
Use a 0.1g scale and a clean glass spray bottle with a tight cap. Fragrance oils total 6.0g (20%); perfumer's alcohol 24.0g.
Top: blackcurrant 0.5g, pear 0.8g.
Heart: iris 0.8g, jasmine 0.7g, orange blossom 0.6g.
Base: praline 1.1g, vanilla 0.7g, patchouli 0.4g, tonka bean 0.4g.
Total batch: 30.0g.
Method: weigh base oils into the bottle first, add heart oils, then top oils. Swirl gently 10 seconds. Pour in the alcohol, cap tightly, shake 30 seconds. Macerate 14 days in a cool, dark place, shaking once daily during week one. Rest 2 days undisturbed before first spray.
Patch test before wearing: apply a drop to your inner elbow, wait 24 hours, and skip it if irritation appears."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)


if __name__ == "__main__":
    main()
