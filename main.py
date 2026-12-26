"""Parmesan Lace Crust: a one-line grilled cheese built on contrast.

Thick white bread is the scaffold here, sturdy enough to carry two
melting cheeses without collapsing into a soggy middle. Mayo goes on
the outsides instead of butter because its oil-and-egg emulsion browns
evenly and crisps edge to edge, even where the pan runs a touch hot.
Inside, American cheese brings the reliable, glossy melt while
Monterey Jack adds a milder, stretchier pull, so the center reads as
one molten layer rather than two separate slices. A thin smear of
Dijon is the quiet counterpoint: just enough acidity and mustard heat
to keep all that fat from tasting flat. Medium-low heat for three
minutes a side gives the interior time to liquefy before the exterior
overshoots. The finishing move is the flip onto grated parmesan,
which fries into a brittle, lacy cheese crust -- salty, shattering,
and completely different in texture from the soft crumb beneath it.
That final parmesan lattice is the signature: it turns an ordinary
pan-fried sandwich into something with a crisp, frico-like shell.
"""

import os
from pathlib import Path

ENTRY = (
    "Spread mayo on thick white bread outsides, layer American and "
    "Monterey Jack with a smear of Dijon inside, medium-low 3min a "
    "side\u2014flip onto grated parmesan for a lacy cheese crust."
)


def output_path() -> Path:
    """Resolve where entry.txt belongs, grader directory first."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
