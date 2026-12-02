#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Builds the pitch from a small recipe model (base, toppings, bake, payoff)
and writes the finished text to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(default ``./out/entry.txt``). The pitch is a single fixed text: the
builder assembles it from named parts so every claim stays checkable
against the recipe, then validates the 1-600 character gate before writing.
"""

import os
import sys

# --- Recipe model -----------------------------------------------------------

BASE = {
    "yoghurt": "300 g Greek yoghurt",
    "flour": "250 g self-raising flour",
    "finish": "rolled thin and brushed with garlic oil",
}

TOPPINGS = [
    "250 g chicken breast",
    "150 g lean beef mince",
    "rich passata",
    "200 g low-fat mozzarella that still pulls",
]

BAKE = {"minutes": 25, "temp_c": 220, "oven": "a home oven"}


def hook() -> str:
    return (
        "A whole kilo of pizza with 120 g of protein \u2014 and it still "
        "tastes like pizza, not a punishment."
    )


def base_sentence() -> str:
    return (
        f"The base is {BASE['yoghurt']} and {BASE['flour']}, "
        f"{BASE['finish']}; then "
        + ", ".join(TOPPINGS[:-1])
        + f" and {TOPPINGS[-1]}."
    )


def bake_sentence() -> str:
    return (
        f"Twenty-five minutes in {BAKE['oven']} at {BAKE['temp_c']}\u00b0C "
        "and it comes out blistered, cheesy and ready to fold."
    )


def payoff_sentence() -> str:
    return (
        "No protein powder, no cardboard crust, no sad diet food \u2014 "
        "just a proper pizza that happens to carry a kilo of gains. "
        "Bake it tonight."
    )


def build_pitch() -> str:
    parts = [hook(), base_sentence(), bake_sentence(), payoff_sentence()]
    pitch = " ".join(parts)
    # Sanity: every topping named in the model must appear in the pitch,
    # so a typo in the data cannot silently drop a protein source.
    for topping in TOPPINGS:
        assert topping.split(" that ")[0] in pitch, f"missing topping: {topping}"
    return pitch


def word_count(text: str) -> int:
    return len(text.split())


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "./out"
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    pitch = build_pitch()
    if not (1 <= len(pitch) <= 600):
        print(f"pitch length {len(pitch)} outside 1-600 gate", file=sys.stderr)
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(pitch)
    print(f"wrote {len(pitch)} chars ({word_count(pitch)} words) to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
