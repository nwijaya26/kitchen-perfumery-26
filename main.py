# Kitchen Perfumery: an original inspired-by La Vie Est Belle recipe.
# 100g batch, whole grams only: 20g note oils + 80g perfumer's alcohol.
from pathlib import Path
import os

RECIPE = (
    "La Vie Est Belle at home: an original inspired-by blend from its public notes only.\n"
    "Makes 100g (20g cosmetic note oils + 80g perfumer's alcohol), whole grams only"
    "—a kitchen scale reads each line, no drops or fractions.\n"
    "Top: blackcurrant 2g, pear 3g. Heart: iris 4g, jasmine 2g, orange blossom 2g. "
    "Base: praline 3g, vanilla 2g, patchouli 1g, tonka bean 1g.\n"
    "1. Clean glass bottle on scale, press tare. Add base, then heart, then top oils, "
    "taring after each; swirl 10 seconds.\n"
    "2. Add alcohol away from flame, cap, shake gently 30 seconds, label with the date.\n"
    "3. Macerate 14 days in a dark cupboard, shaking daily the first week. Test on paper: "
    "fruity opening, powdery iris heart, sweet praline dry-down.\n"
    "Patch test first: dab a little inside your elbow, wait 24 hours, "
    "wear only if skin stays calm."
)


def deliver() -> None:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    deliver()
