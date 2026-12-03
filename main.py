#!/usr/bin/env python3
"""One Pan, One Perfect Omelette - writes the complete recipe to /output/entry.txt.

Pure stdlib. The text is the whole entry: exact amounts, step-by-step
cooking with times and heat, two variations, three tips. Gate: 1-1000 chars.
"""
import os

RECIPE = """ONE PAN, ONE PERFECT OMELETTE - serves 1.
You need: 3 large eggs, 1 tbsp cold water, 1/4 tsp salt, a pinch of pepper, 1 tbsp butter, 30 g grated Gruyere, 2 tbsp diced ham, 1 tbsp chives.
1. Whisk eggs, water, salt and pepper 20 seconds until just blended.
2. Melt butter in a 20 cm non-stick pan over medium heat, 1 minute, until foaming.
3. Pour in eggs. Stir gently 20 seconds, scraping edges in, then leave 30 seconds.
4. Scatter cheese and ham over one half. Cook 30 seconds more, until just glossy on top.
5. Fold in half, slide onto a warm plate, rest 30 seconds, add chives. Eat at once.
VARIATIONS: (1) Kimchi & mozzarella - swap ham for 2 tbsp chopped kimchi, Gruyere for mozzarella, top with sesame. (2) Apple, Cheddar & sage - saute 1/4 diced apple in the butter 1 minute first, Cheddar and sage.
TIPS: (1) Cold water, not milk, keeps it fluffy. (2) Pull the pan off the heat 10 seconds early - it finishes itself. (3) Never brown the butter or eggs: golden, never rubbery."""


def main():
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} chars, must be 1-1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
