"""Write the inspired-by Bleu de Chanel kitchen perfume recipe (762 chars).

The entry is one DIY perfume recipe in grams built only from the public
notes (lemon, grapefruit, mint, ginger, cedarwood, sandalwood, incense):
8.0 g of oils in a balanced top/heart/base pyramid plus 32 g perfumer's
alcohol (20% dilution, 40 g bottle), beginner mixing steps, 3-4 week
maceration in a cool dark cupboard, and a 24-hour patch-test note.
"""

import os

ENTRY = (
    "Bleu-inspired kitchen perfume, 40 g bottle (20% oils). Weigh on a "
    "0.1 g scale: lemon 1.6 g, mint 0.5 g, grapefruit 1.8 g, ginger "
    "0.9 g, cedarwood 1.4 g, sandalwood 1.2 g, incense 0.6 g (8.0 g "
    "oils), plus 32 g perfumer's alcohol. Pyramid: lemon-mint top, "
    "grapefruit-ginger heart, cedar-sandalwood-incense base.\n"
    "Mix: put base notes in a clean glass bottle first, add heart, then "
    "top; swirl 1 minute. Pour in alcohol slowly, cap, shake 30 "
    "seconds. Macerate in a cool dark cupboard 3-4 weeks, shaking once "
    "daily the first week; it turns smoother and less sharp. If cloudy, "
    "rest 2 days and pour through a coffee filter. Label with the "
    "date.\n"
    "Patch test: dab a drop on the inner elbow, wait 24 hours; if red "
    "or itchy, do not wear it. Keep citrus skin out of strong sun."
)


def main() -> None:
    # Gate guard: the entry must be 1-800 characters, never blank.
    assert 1 <= len(ENTRY) <= 800 and ENTRY.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
