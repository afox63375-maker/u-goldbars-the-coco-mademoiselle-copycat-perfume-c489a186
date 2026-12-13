"""Paris Weekend: an original Coco Mademoiselle-inspired DIY perfume recipe.

Writes one short recipe text to entry.txt in MAKEFUN_OUTPUT_DIR
(falling back to /output), exactly as the bounty gate expects.
"""

import os
from pathlib import Path

RECIPE = """Paris Weekend - Coco Mademoiselle-inspired DIY perfume (10 ml)
Need: 10 ml spray bottle, small funnel, 8 ml plain vodka or perfumer's alcohol.
Base: 2 drops patchouli, 2 vetiver, 3 vanilla, 4 white-musk (or ambrette) oil.
Heart: 4 drops May rose, 4 jasmine, 2 lychee fragrance oil.
Top: 5 drops Sicilian orange, 5 bergamot oil.
1) Add base oils to the bottle, swirl. 2) Add heart, then top, swirling again: building bottom-up stops citrus drowning the base. 3) Top up with alcohol, cap, shake 30 seconds. 4) Rest 48 hours in a dark cupboard, shaking daily; sniff on paper, add 1-2 drops orange if heavy.
Patch-test your wrist first; keep from eyes. Bright citrus over rose-jasmine, drying to soft vanilla-musk: my own take, not Chanel's formula.
"""


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
