"""Emit the reusable product-photo prompt formula for this entry."""
from pathlib import Path

FORMULA = (
    "Template: [product] on [background], [lighting], shot at [angle] "
    "with [lens], [style], soft shadow, crisp label, no hands, no text. "
)
EXAMPLE = (
    "Example: matte black water bottle on warm beige, window light from "
    "left, 45-degree angle, 85mm lens, premium minimal e-commerce style, "
    "soft shadow, crisp label, no hands, no text."
)

if __name__ == "__main__":
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(FORMULA + EXAMPLE, encoding="utf-8")
