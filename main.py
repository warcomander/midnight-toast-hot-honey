"""Midnight Hot-Honey Toast — make.fun entry.

Writes the recipe text to entry.txt in $MAKEFUN_OUTPUT_DIR
(default /output) and prints it to stdout.
Deterministic: stdlib only, no network, no clock, no randomness.
Four ingredients besides the bread: butter, honey, chili flakes, Parmesan.
"""

import os
from pathlib import Path

TEXT = """Midnight Hot-Honey Toast

One thick slice of sourdough. Toast it until deep golden and crackling at the edges. While it is still hot, butter it generously so the butter melts into the crumb. Drizzle 1 tablespoon of honey in slow ribbons, scatter a pinch of chili flakes, then snow over 2 tablespoons of finely grated Parmesan. Eat it at once, over the sink, while the honey is still warm and the chili is still buzzing."""

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    out_dir = Path(OUTPUT_DIR)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
