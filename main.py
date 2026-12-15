# Kitchen Perfumery, round seven: the 30g batch was too timid.
# At 15% its smallest notes were only 0.3g, where one 0.1g tick on a
# kitchen scale is a third of the dose, so a beginner could follow
# every instruction and still land far from the intended balance.
# This version grows to a 40.0g bottle at 20%: 8.0g of oils in 32.0g
# of alcohol, still one 50ml spray bottle, and now no note is under
# 0.6g, so the same scale tick is at most a sixth of any dose. The
# tare-once running totals stay, because checking add-against-total
# at every note is what makes the weighing followable at all.
# Iris is still the biggest dose for the powdery heart and praline
# second; the sweet base carries nearly half the oils, patchouli
# doubles to 0.6g so it actually grounds the dry-down, and the
# pear-blackcurrant top stays a light lift rather than the main act.
from pathlib import Path
import os

eight_gram_oil_recipe = (
    "Inspired-by La Vie Est Belle: original blend, public notes only.\n"
    "Makes 40.0g EDP at 20%: 8.0g fragrance oils (no note under 0.6g) + "
    "32.0g perfumer's alcohol = 40.0g.\n"
    "0.1g kitchen scale: tare 50ml glass spray bottle once; add "
    "base→heart→top (add→total), clean pipette each: patchouli 0.6→0.6g, "
    "tonka bean 0.9→1.5g, vanilla 1.0→2.5g, praline 1.4→3.9g; "
    "orange blossom 0.6→4.5g, jasmine 0.7→5.2g, iris 1.6→6.8g; "
    "pear 0.6→7.4g, blackcurrant 0.6→8.0g.\n"
    "1. Pipette dropwise near each total; swirl 10 seconds.\n"
    "2. Away from flame, add alcohol to 40.0g. Cap, shake 30 seconds, "
    "label date.\n"
    "3. Macerate 14 days dark/cool, shaking 10 seconds daily week one. "
    "Pear-blackcurrant lift, powdery iris, praline-vanilla-tonka "
    "dry-down.\n"
    "Patch test: small dab inside elbow, wait 24 hours; wear only if "
    "skin stays calm."
)


def pour_entry_file() -> None:
    # The grader hands us a fresh output folder; writing exactly one
    # UTF-8 entry.txt there is the whole job of this little program.
    output_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_folder.mkdir(parents=True, exist_ok=True)
    (output_folder / "entry.txt").write_text(
        eight_gram_oil_recipe + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    pour_entry_file()
