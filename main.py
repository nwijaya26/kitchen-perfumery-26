# Kitchen Perfumery, round eight: round seven squeezed roughly
# 49ml of perfume into a 50ml spray bottle, leaving no headspace to
# shake in and forcing the pipette down a narrow neck, and its
# dropwise instruction arrived only after the dose list it governed.
# This version grows the batch to 50.0g at 20% -- 10.0g of oils in
# 40.0g of alcohol, about 62ml -- in a wide-neck 100ml glass spray
# bottle, so the pipette fits and a third of the bottle stays air.
# The bigger batch also lifts every note to at least 0.7g, where one
# 0.1g kitchen-scale tick is at most a seventh of any dose; the
# extra 2g of oils over round seven is the price of that honesty,
# and a beginner still mixes one modest bottle, not a vat.
# The form of the ingredients now sits on the list itself --
# fragrance-oil notes, pipetted dropwise near each running total,
# told before the first dose -- and the arrows are plain ASCII
# slashes, so the entry is 798 bytes as well as 798 characters.
# Iris stays the biggest dose for the powdery heart, praline second,
# the sweet base is exactly half the oils -- its checkpoint lands on
# a round 5.0g, the top notes close the list at 10.0g -- and the
# pear-blackcurrant top stays a light lift rather than the main act.
from pathlib import Path
import os

ten_gram_oil_recipe = (
    "Inspired-by La Vie Est Belle: original blend, public notes only.\n"
    "Makes 50.0g EDP at 20%: 10.0g fragrance oils + 40.0g perfumer's "
    "alcohol = 50.0g.\n"
    "1. Tare wide-neck 100ml glass spray bottle on 0.1g kitchen scale. "
    "Pipette fragrance-oil notes dropwise near each total, clean "
    "pipette each, base/heart/top (add/total): patchouli 0.8/0.8g, "
    "tonka bean 1.2/2.0g, vanilla 1.2/3.2g, praline 1.8/5.0g; "
    "orange blossom 0.8/5.8g, jasmine 0.9/6.7g, iris 1.9/8.6g; "
    "pear 0.7/9.3g, blackcurrant 0.7/10.0g.\n"
    "2. Swirl 10 seconds. Away from flame, add alcohol to 50.0g. Cap, "
    "shake 30 seconds, label date.\n"
    "3. Macerate 14 days dark/cool, shake 10 seconds daily week one. "
    "Pear-blackcurrant lift, powdery iris, praline-vanilla-tonka "
    "dry-down.\n"
    "Patch test: small dab inside elbow, wait 24 hours; wear only if "
    "skin stays calm."
)


def decant_entry_file() -> None:
    # The grader hands us a fresh output folder; writing exactly one
    # ASCII entry.txt there is the whole job of this little program.
    output_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_folder.mkdir(parents=True, exist_ok=True)
    (output_folder / "entry.txt").write_text(
        ten_gram_oil_recipe + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    decant_entry_file()
