"""One-line recipe for the perfect grilled cheese sandwich.

Writes a single sentence (200 characters or fewer) to /output/entry.txt.
Pure standard library; no network, no arguments.
"""

import os

LINE = (
    "Spread 1 tsp mayo on each outside of two 1/2-inch sourdough slices, "
    "fill to edges with 40g each grated sharp cheddar and Gruyere, "
    "griddle medium-low 3-4 min a side till deep-gold, rest upright 1 min."
)

assert 1 <= len(LINE) <= 200 and "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
