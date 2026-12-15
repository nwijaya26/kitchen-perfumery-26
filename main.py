# Kitchen Perfumery: an original inspired-by La Vie Est Belle recipe.
# 100g batch, whole grams only: 20g note oils + 80g perfumer's alcohol.
from pathlib import Path
import os

RECIPE = (
    "Inspired-by La Vie Est Belle: original blend, public notes only.\n"
    "Makes 100g in one bottle: 20g cosmetic fragrance oils + "
    "80g perfumer's alcohol.\n"
    "Oils in order (add→scale total): Base patchouli 1→1g, tonka bean 1→2g, "
    "vanilla 2→4g, praline 3→7g; Heart orange blossom 2→9g, jasmine 2→11g, "
    "iris 4→15g; Top pear 3→18g, blackcurrant 2→20g.\n"
    "1. Tare 150ml glass bottle on kitchen scale once, never again; add oils in "
    "order, dropwise near each → total; swirl 10 seconds.\n"
    "2. Away from flame, add alcohol to 100g total. Cap, shake 30 seconds, "
    "date it.\n"
    "3. Macerate 14 days in dark; shake 10 seconds daily week one, then rest. "
    "Day 14 paper test: pear, powdery iris (biggest dose), praline dry-down; "
    "patchouli grounds without muddying.\n"
    "Patch test: dab inside elbow, wait 24 hours; wear only if skin stays calm."
)


def deliver() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver()
