"""Entry: inspired-by J'adore kitchen perfumery.

One short DIY recipe, written to entry.txt, using
only the public notes: pear, melon, magnolia, peach,
mandarin, bergamot; jasmine, lily-of-the-valley,
tuberose, freesia, rose, orchid, plum, violet; musk,
vanilla, cedar, blackberry. Grams, mixing order from
base to heart to top, maceration, patch-test safety.
An original inspired-by blend, not the formula.
"""
import os

TEXT = (
    "Inspired-by golden floral (30 ml, ~15% oils): base "
    "musk 0.6 g, vanilla 0.4 g, cedar 0.3 g, blackberry "
    "0.2 g; heart jasmine 0.7 g, lily-of-the-valley 0.4 g, "
    "tuberose 0.5 g, freesia 0.3 g, rose 0.5 g, orchid "
    "0.2 g, plum 0.3 g, violet 0.2 g; top pear 0.4 g, "
    "melon 0.3 g, magnolia 0.3 g, peach 0.3 g, mandarin "
    "0.3 g, bergamot 0.4 g; top to 30 g with perfumer's "
    "alcohol. Stir base oils into the vial first, then "
    "heart, then top, swirling a minute between layers. "
    "Add alcohol in two halves, cap, shake, and macerate "
    "dark and cool 3 weeks, shaking weekly (the florals "
    "bloom by week 2). Safety: "
    "patch-test one spray on inner elbow, wait 24 h; "
    "skip if red or itchy, keep from flame and eyes."
)


def check_recipe(text):
    # Every named public note present, safety included.
    for note in ("pear", "melon", "magnolia", "peach",
                 "mandarin", "bergamot", "jasmine",
                 "lily-of-the-valley", "tuberose",
                 "freesia", "rose", "orchid", "plum",
                 "violet", "musk", "vanilla", "cedar",
                 "blackberry"):
        assert note in text, note
    assert "patch-test" in text and "macerate" in text
    return text


def main():
    check_recipe(TEXT)
    assert "\n" not in TEXT and len(TEXT) <= 1000, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
