"""Pitch the 1 kg High-Protein Pizza.

Writes the single-line entry to entry.txt.
"""

import os

ENTRY = (
    "A whole kilo of pizza with 120 g of protein — and it still tastes like "
    "pizza, not a punishment. The base is 300 g Greek yoghurt and 250 g "
    "self-raising flour, rolled thin and brushed with garlic oil; then 250 g "
    "chicken breast, 150 g lean beef mince, rich passata and 200 g low-fat "
    "mozzarella that still pulls. Twenty-five minutes in a home oven at "
    "220°C and it comes out blistered, cheesy and ready to fold. No protein "
    "powder, no cardboard crust, no sad diet food — just a proper pizza that "
    "happens to carry a kilo of gains. Bake it tonight."
)

MAX_CHARS = 600


def main() -> None:
    if not (1 <= len(ENTRY) <= MAX_CHARS):
        raise ValueError(f"entry length {len(ENTRY)} outside 1..{MAX_CHARS}")
    if ENTRY.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "./out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("read-back mismatch: entry.txt does not match ENTRY")

    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
