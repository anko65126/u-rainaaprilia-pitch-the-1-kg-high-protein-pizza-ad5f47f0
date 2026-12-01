#!/usr/bin/env python3
"""Write one pitch for the 1 kg high-protein pizza to /output/entry.txt.

The whole program is one fixed string written to one file, so repeated
runs agree byte for byte. The pitch is 591 characters, inside the
contest's 1-600 gate. It keeps the 1 kg high-protein pizza as its
subject throughout, names the ingredients and amounts that carry it
to 112 grams of protein, sells the eating instead of the compromise,
and stays practical for a home oven and one supermarket shop.
"""

import os

# One short pitch for the 1 kg high-protein pizza recipe.
ENTRY = (
    "One kilo of pizza, 112 grams of protein, no compromise. The "
    "base is 250g flour kneaded with 200g Greek yoghurt, so the "
    "crust stays chewy inside and crisp at the edge. Top it with "
    "200g sliced chicken breast, 120g mozzarella, 80g tomato sauce, "
    "red onion and oregano, then bake at 220°C for 12 minutes in a "
    "home oven. The chicken carries the protein, the yoghurt dough "
    "carries the tang, and the cheese still pulls in strings. Chilli "
    "honey on top is optional and worth it. Everything comes from "
    "one supermarket shop, nothing needs a special order. It feeds "
    "two hungry people, or one person twice."
)

# Character gate published in the competition rules.
LOWEST, HIGHEST = 1, 600


def main() -> None:
    size = len(ENTRY)
    if not LOWEST <= size <= HIGHEST:
        raise ValueError(f"entry is {size} characters, outside 1-600")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    with open("/output/entry.txt", encoding="utf-8") as handle:
        if handle.read() != ENTRY:
            raise ValueError("round-trip check failed for entry.txt")


if __name__ == "__main__":
    main()
