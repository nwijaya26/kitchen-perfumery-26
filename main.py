# Kitchen Perfumery, round nine: the weighed blend itself is left
# exactly as round eight had it -- 50.0g at 20%, 10.0g of fragrance
# oils in 40.0g of alcohol, every note at least 0.7g so a 0.1g
# kitchen-scale tick stays a small fraction of any dose, iris the
# biggest dose, praline second, the sweet base exactly half the
# oils with its checkpoint on a round 5.0g. What changes is only
# the wording a first-timer might have to guess at. The bottle is
# now plainly called perfume rather than EDP, since 20% sits at
# the top of that label's range, and the alcohol carries its 95%
# strength so nobody has to guess which bottle to buy. Each oil
# note gets a new pipette -- not a cleaned one, whose leftover
# scent could carry over -- and only the last drops go in slowly
# to reach its running total, instead of the whole dose drop by
# drop. The patch test uses one spray from the same spray bottle
# the recipe is mixed in, not a dab from somewhere else. Every
# swap is character-neutral, so the entry stays 798 bytes and
# 798 characters including its trailing newline, all plain ASCII.
from pathlib import Path
import os

new_pipette_fifty_gram_recipe = (
    "Inspired-by La Vie Est Belle: original blend, public notes only.\n"
    "Makes 50.0g perfume at 20%: 10.0g fragrance oils + 40.0g 95% "
    "perfumer's alcohol.\n"
    "1. Tare wide-neck 100ml glass spray bottle on 0.1g kitchen scale. "
    "New pipette per oil note: add most of each, last drops only to "
    "its total, base/heart/top (add/total): patchouli 0.8/0.8g, "
    "tonka bean 1.2/2.0g, vanilla 1.2/3.2g, praline 1.8/5.0g; "
    "orange blossom 0.8/5.8g, jasmine 0.9/6.7g, iris 1.9/8.6g; "
    "pear 0.7/9.3g, blackcurrant 0.7/10.0g.\n"
    "2. Swirl 10 seconds. Away from flame, add alcohol to 50.0g. Cap, "
    "shake 30 seconds, label date.\n"
    "3. Macerate 14 days dark/cool, shake 10 seconds daily week one. "
    "Pear-blackcurrant lift, powdery iris, praline-vanilla-tonka "
    "dry-down.\n"
    "Patch test: one spray inside elbow, wait 24 hours; wear only if "
    "skin stays calm."
)


def write_spray_bottle_entry() -> None:
    # The grader hands us a fresh output folder; writing exactly one
    # ASCII entry.txt there is the whole job of this little program.
    output_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_folder.mkdir(parents=True, exist_ok=True)
    (output_folder / "entry.txt").write_text(
        new_pipette_fifty_gram_recipe + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    write_spray_bottle_entry()
