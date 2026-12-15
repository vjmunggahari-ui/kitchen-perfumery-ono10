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


NOTES = ["blackcurrant", "pear", "iris", "jasmine", "orange blossom",
         "praline", "vanilla", "patchouli", "tonka bean"]
# Oil amounts in grams, in the order they appear in TEXT.
OIL_GRAMS = [0.5, 0.8, 0.8, 0.7, 0.6, 1.1, 0.7, 0.4, 0.4]


def self_check(path):
    """Read the written file back and verify it against the recipe."""
    with open(path, encoding="utf-8") as f:
        written = f.read()
    assert written == TEXT, "entry.txt does not match TEXT"
    assert 1 <= len(TEXT) <= 800, "entry length out of range"
    for note in NOTES:
        assert note in TEXT, "missing note: " + note
    assert abs(sum(OIL_GRAMS) - 6.0) < 1e-9, "oils must total 6.0g"
    assert TEXT.splitlines()[-1].startswith("Patch test"), \
        "last line must be the patch-test note"


def main():
    path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    self_check(path)


if __name__ == "__main__":
    main()
