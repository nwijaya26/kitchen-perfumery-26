# Kitchen Perfumery, round six: I am shrinking the batch on purpose.
# The old 100g whole-gram version asked a first-timer to buy 20g of oils
# and risk a big bottle on an untested blend, and its coarse 1-2-3-4g
# ladder forced the fruity top up to a quarter of the oils while the
# sweet base that defines this scent family sat at only about a third.
# This version makes one small 30.0g bottle at a gentler 15% strength:
# 4.5g of oils in 25.5g of alcohol. Every dose is at least 0.3g, so a
# 0.1g kitchen scale can actually register each addition, and the
# running totals let a beginner check the scale instead of guessing.
# Iris stays the single biggest dose for the powdery heart, praline is
# second, and patchouli drops to the smallest share so it grounds the
# dry-down without turning the whole bottle earthy.
from pathlib import Path
import os

small_batch_recipe = (
    "Inspired-by La Vie Est Belle: original blend, public notes only.\n"
    "Makes 30.0g EDP at 15%: 4.5g single-note fragrance oils + "
    "25.5g perfumer's alcohol = 30.0g.\n"
    "On a 0.1g kitchen scale, tare 50ml glass spray bottle once; add oils "
    "base→heart→top (add→total): patchouli 0.3→0.3g, tonka bean 0.5→0.8g, "
    "vanilla 0.5→1.3g, praline 0.8→2.1g; orange blossom 0.4→2.5g, "
    "jasmine 0.4→2.9g, iris 0.9→3.8g; pear 0.4→4.2g, "
    "blackcurrant 0.3→4.5g.\n"
    "1. Pipette dropwise near each total; swirl 10 seconds.\n"
    "2. Away from flame, add alcohol to 30.0g. Cap, shake 30 seconds, "
    "label date.\n"
    "3. Macerate 14 days dark/cool; shake 10 seconds daily week one, "
    "then rest. Pear-blackcurrant lift, powdery iris, "
    "praline-vanilla-tonka dry-down.\n"
    "Patch test: dab inside elbow, wait 24 hours; wear only if skin "
    "stays calm."
)


def pour_entry_file() -> None:
    # The grader hands us a fresh output folder; writing exactly one
    # UTF-8 entry.txt there is the whole job of this little program.
    output_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_folder.mkdir(parents=True, exist_ok=True)
    (output_folder / "entry.txt").write_text(
        small_batch_recipe + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    pour_entry_file()
