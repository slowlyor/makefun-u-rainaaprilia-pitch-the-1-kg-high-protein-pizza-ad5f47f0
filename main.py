#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch (1-600 chars) to /output/entry.txt.
Stdlib only, deterministic.
"""

import os

PITCH = (
    "One kilo of pizza, 118 grams of protein - and it still tastes like pizza night. "
    "The crust is a lean blend of 300g strong flour and 200g Greek yoghurt, baked thin and chewy. "
    "On top: 150g tomato passata, 180g low-fat mozzarella, 120g shredded chicken breast, "
    "80g turkey ham and spinach. "
    "The maths: chicken brings about 37g, mozzarella 32g, yoghurt 20g - lean dairy and chicken "
    "carry the protein, so every slice is filling, not heavy. "
    "No protein powder, no cardboard crust - just a hot, golden, proper pizza. "
    "Twelve minutes at 240C in a home oven, and dinner fuels your evening. "
    "Bake it tonight."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    text = PITCH.strip()
    assert 1 <= len(text.encode("utf-8")) <= 600, "entry must be 1-600 chars"
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
