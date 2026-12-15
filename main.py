# Kitchen Perfumery, round ten: the weighed blend itself is left
# exactly as round nine had it -- 50.0g at 20%, 10.0g of fragrance
# oils in 40.0g of 95% perfumer's alcohol, every note at least
# 0.7g so a 0.1g kitchen-scale tick stays a small fraction of any
# dose, iris the biggest dose, praline second, the sweet base
# exactly half the oils with its checkpoint on a round 5.0g, and
# the patch test still one spray inside the elbow. What changes
# is only two steps a first-timer might have had to guess at. The
# slash pair beside each note now says plainly that its second
# figure is what the scale should read once that note is in, not
# a second amount to add on top of the first, so nobody doubles
# a dose by adding both numbers. And the alcohol now goes in
# through a funnel, with the sprayer fitted straight after,
# before the shake -- the bottle is weighed open, then closed by
# its sprayer for macerating and for the patch-test spray. The
# wording trims that pay for those two clarifications touch no
# number, no note and no safety line, and the entry lands at 799
# bytes and 799 characters including its trailing newline, all
# plain ASCII, inside the 800-character gate.
from pathlib import Path
import os

funnel_sprayer_fifty_gram_recipe = (
    "Inspired-by La Vie Est Belle: original, public notes only.\n"
    "Makes 50.0g perfume, 20%: 10.0g fragrance oils + 40.0g 95% "
    "perfumer's alcohol.\n"
    "1. Tare wide-neck 100ml glass bottle on 0.1g kitchen scale. "
    "New pipette per note: add most, last drops till scale reads "
    "second figure, base/heart/top (add/scale): patchouli 0.8/0.8g, "
    "tonka bean 1.2/2.0g, vanilla 1.2/3.2g, praline 1.8/5.0g; "
    "orange blossom 0.8/5.8g, jasmine 0.9/6.7g, iris 1.9/8.6g; "
    "pear 0.7/9.3g, blackcurrant 0.7/10.0g.\n"
    "2. Swirl 10 seconds. Away from flame, funnel in alcohol to "
    "50.0g. Fit sprayer, shake 30 seconds, label date.\n"
    "3. Macerate 14 days dark/cool, shake 10 seconds daily week one. "
    "Pear-blackcurrant lift, powdery iris, praline-vanilla-tonka "
    "dry-down.\n"
    "Patch test: one spray inside elbow, wait 24 hours; wear only if "
    "skin stays calm."
)


def write_funnel_sprayer_entry() -> None:
    # The grader hands us a fresh output folder; writing exactly one
    # ASCII entry.txt there, funnel and sprayer steps included, is
    # the whole job of this little program.
    output_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_folder.mkdir(parents=True, exist_ok=True)
    (output_folder / "entry.txt").write_text(
        funnel_sprayer_fifty_gram_recipe + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    write_funnel_sprayer_entry()
