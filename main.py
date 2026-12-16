#!/usr/bin/env python3
"""Save the oversalted soup: rescue plan, hand-written."""
import os
from pathlib import Path

TEXT = """1. Ladle out one third of the broth; keep it aside.
2. Top the pot back up with hot water, plus 200 g diced potato and
   one chopped carrot. Simmer 10 minutes.
3. Taste. Still salty? Stir in 1 teaspoon sugar and the juice of
   half a lemon; acid and sweetness blunt salt without hiding it.
4. Add a knob of butter or a splash of cream, then fresh herbs.
5. Serve the reserved broth at the table for anyone who wants more
   salt, instead of salting the whole pot again.

Why it works: dilution lowers the salt concentration, potato and
carrot add unsalted bulk, and acid, fat and sweetness rebalance
how salty each spoonful tastes.
"""


def main():
    words = len(TEXT.split())
    assert words <= 120, words
    assert "potato" in TEXT and "lemon" in TEXT
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(f"soup rescued in {words} words")


if __name__ == "__main__":
    main()
