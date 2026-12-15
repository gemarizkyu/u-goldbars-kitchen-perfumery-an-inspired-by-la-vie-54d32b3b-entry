"""Kitchen Perfumery: inspired-by La Vie Est Belle recipe (program/v1).

Writes one short DIY perfume recipe to /output/entry.txt.
Deterministic: fixed text, no clock, randomness, network, or input.
Standard library only.
"""

from pathlib import Path

RECIPE = (
    "La Vie, Kitchen Version (inspired-by, not the original)\n"
    "Makes 30.0 g eau de parfum (20% fragrance); use a 0.1 g scale.\n"
    "Top: blackcurrant accord 0.4 g, pear accord 0.5 g.\n"
    "Heart: iris butter 0.5 g, jasmine absolute 0.7 g, "
    "orange blossom absolute 0.6 g.\n"
    "Base: praline accord 0.9 g, vanilla absolute 1.0 g, "
    "patchouli oil 0.5 g, tonka bean absolute 0.9 g.\n"
    "Perfumer's alcohol 24.0 g (fragrance total 6.0 g).\n"
    "1. Tare a glass beaker; weigh in base, then heart, then top. "
    "Stir 1 minute.\n"
    "2. Add alcohol slowly, stir 1 minute, funnel into a dark "
    "spray bottle; cap tightly.\n"
    "3. Macerate 3 weeks, cool and dark: shake daily in week 1, "
    "then twice weekly. Rest 2 days; wear 1-2 sprays.\n"
    "Patch test: dab on your inner elbow, wait 24 hours, and do "
    "not wear it if your skin reacts."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 800, f"recipe is {len(RECIPE)} chars"
    assert RECIPE.strip(), "recipe must not be only whitespace"
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(RECIPE, encoding="utf-8")
    except OSError:
        out = Path(__file__).resolve().parent / "output" / "entry.txt"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(RECIPE, encoding="utf-8")
    print(f"wrote {out} ({len(RECIPE)} chars)")


if __name__ == "__main__":
    main()
