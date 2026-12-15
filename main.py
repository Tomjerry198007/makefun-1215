"""Kitchen-perfumery recipe entry: original pear-iris formula."""
from pathlib import Path

TITLE_AND_FORMULA = (
    "Sweet Pear Iris (original, inspired by classic pear-iris-praline "
    "perfumes; not a copy)\n"
    "Grams for 10g: perfumer's alcohol 6.2g, pear accord 0.8g, "
    "blackcurrant bud 0.3g, iris butter 0.6g, jasmine absolute 0.4g, "
    "orange blossom 0.3g, praline accord 0.5g, vanilla oleoresin 0.3g, "
    "patchouli 0.3g, tonka bean absolute 0.3g. Total 10.0g.\n"
)
METHOD_AND_SAFETY = (
    "Method: dissolve vanilla, tonka, praline and patchouli in alcohol; "
    "add iris, jasmine and orange blossom; add pear and blackcurrant last. "
    "Seal, shake, macerate 2-3 weeks cool and dark, shaking every few days. "
    "Chill, filter into a clean spray bottle, rest 48 hours.\n"
    "Safety: flammable; patch-test first; avoid eyes and broken skin; "
    "stop if irritation occurs. No medical claims."
)

target = Path("/output/entry.txt")
target.parent.mkdir(parents=True, exist_ok=True)
target.write_text(TITLE_AND_FORMULA + METHOD_AND_SAFETY, encoding="utf-8")
