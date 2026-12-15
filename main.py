"""Kitchen Belle -- an original inspired-by perfume a beginner can mix.

Drafting notes
--------------
The brief rewards trust, not cleverness, so the recipe is built around
arithmetic a first-timer can check on the bottle: nine public-note
oils in half-gram steps that sum to exactly 10.0g, plus 40.0g of
perfumer's alcohol, for a clean 50.0g batch at 20% strength. Half-gram
steps matter because a cheap 0.1g kitchen scale can actually register
them; a formula calling for 0.03g of anything would be unmixable at a
kitchen table however accurate it looked on paper.

The balance follows the note pyramid the sponsor published. Pear leads
the top because the opening should read bright and fruity, with
blackcurrant just behind it for the tart edge. Iris is the largest
heart note since the powdery floral core is the signature of this
family, while jasmine and orange blossom support rather than compete.
In the base, praline carries the gourmand sweetness, vanilla and
tonka round it out, and patchouli is kept to the smallest amount in
the recipe -- half a gram is plenty to ground the blend without
turning it earthy or muddy for a beginner.

The method is written in the order hands actually move: bottle on the
scale, tare between additions so nobody has to do running totals,
base before heart before top so the most volatile materials go in
last, alcohol in two pours so the oils dissolve instead of clouding.
Maceration is a plain fourteen days, dark and cool, with daily gentle
shaking only in week one -- specific enough to follow, undemanding
enough to finish. A blotter test comes before spray-bottling so the
maker judges the scent on paper first.

The patch test closes the text and nothing follows it, because the
brief asks for exactly one safety note at the end. It names a place,
a waiting time and a clear stop condition, and offers no medical
advice beyond not wearing the blend.

Nothing here claims to be the proprietary formula; it is an original
blend assembled only from the published note list, and the title line
says so in the entry itself.
"""

import os

ENTRY = """Kitchen Belle: inspired by La Vie Est Belle's public notes, original gourmand blend (50.0g)
0.5g steps suit a 0.1g kitchen scale. Top: blackcurrant oil 1.0g, pear oil 1.5g. Heart: iris oil 1.5g, jasmine oil 1.0g, orange-blossom oil 1.0g. Base: praline accord 1.5g, vanilla oil 1.0g, patchouli oil 0.5g, tonka-bean oil 1.0g. Perfumer's alcohol 40.0g (oils 10.0g=20%).
Mix in a clean 60ml glass bottle on the scale, taring between additions: base, then heart, then top; swirl 30 seconds. Add half the alcohol, swirl till clear, add the rest, cap, shake gently 1 minute, label/date. Macerate 14 days dark/cool, shaking daily in week 1, then undisturbed. Test on a blotter before spray-bottling.
Patch test: dab a little inside your elbow, wait 24 hours; do not wear it if redness or itching appears."""

# Gate: UTF-8 text of 1-800 characters, not only whitespace. The
# trailing newline written below counts, so keep the whole file in.
assert ENTRY.strip() and 1 <= len(ENTRY) + 1 <= 800, len(ENTRY)
# Every public note must be worked, and the patch test must close it.
for note in ("blackcurrant", "pear", "iris", "jasmine", "orange-blossom",
             "praline", "vanilla", "patchouli", "tonka-bean"):
    assert note in ENTRY, note
assert ENTRY.rstrip().endswith("itching appears.")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
