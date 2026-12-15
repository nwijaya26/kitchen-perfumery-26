# Kitchen Perfumery: an original inspired-by La Vie Est Belle recipe.
# 100g batch, whole grams only: 20g note oils + 80g perfumer's alcohol.
from pathlib import Path
import os

RECIPE = (
    "Inspired-by La Vie Est Belle: original blend, public notes only.\n"
    "Makes 100g: 20g cosmetic fragrance oils + 80g perfumer's alcohol, "
    "whole grams, no drops.\n"
    "Top: blackcurrant 2g, pear 3g. Heart: iris 4g, jasmine 2g, orange blossom 2g. "
    "Base: praline 3g, vanilla 2g, patchouli 1g, tonka bean 1g.\n"
    "1. Dry 150ml glass bottle on kitchen scale; tare. Add base, heart, top, "
    "taring after each; swirl 10 seconds.\n"
    "2. Away from flame, add alcohol until scale reads 100g. Cap, shake 30 seconds, "
    "label date.\n"
    "3. Macerate 14 days, dark cupboard; shake 10 seconds daily week one, then leave "
    "still. Day 14 test on paper: fruity pear, powdery iris (biggest dose), sweet "
    "praline dry-down; 1g patchouli grounds without muddying.\n"
    "Patch test before wearing: dab inside elbow, wait 24 hours, "
    "wear only if skin stays calm."
)


def deliver() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver()
