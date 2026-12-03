#!/usr/bin/env python3
"""One Pan, One Perfect Omelette — writes the recipe to /output/entry.txt.

The recipe is a single deterministic string: exact amounts, step-by-step
cooking with times and heat, two variations, three tips. Pure ASCII,
981 characters, well inside the 1-1000 gate.
"""

import os

# The recipe is assembled from its named sections so each part of the
# brief (title, exact amounts, timed steps, two variations, three tips)
# is visible and checkable on its own; joined in order, it is the
# same single deterministic string as before.
TITLE = "PERFECT GOLDEN OMELETTE - serves 1"
INGREDIENTS = (
    "3 large eggs, 1 tbsp cream, 1 tbsp (14 g) unsalted butter, "
    "30 g nutty Gruyere, grated, 1 tbsp snipped chives, "
    "1/4 tsp fine salt, pinch black pepper"
)
STEPS = [
    "1. Whisk eggs, cream and salt 30 sec, just until combined.",
    "2. Melt butter in a 20 cm pan over medium-low heat, 30 sec, "
    "until foaming, never brown.",
    "3. Pour in eggs. Stir constantly with a spatula for 20 sec, "
    "then leave untouched 30 sec.",
    "4. Scatter cheese and chives over one half, fold, and slide "
    "onto a warm plate.",
]
VARIATIONS = (
    "Variations: Spanish - swap Gruyere for 40 g manchego, whisk in "
    "1/2 tsp smoked paprika, add 2 tbsp diced chorizo. Mushroom and "
    "thyme - saute 50 g sliced mushrooms in the butter for 2 min "
    "before the eggs, add 1 tsp thyme leaves."
)
TIPS = (
    "Tips: Use room-temperature eggs - cold eggs seize and cook "
    "unevenly. Pull the pan off the heat while the centre is still "
    "glossy; residual heat finishes it, a dry pan turns rubbery. "
    "Keep the heat medium-low; high heat browns the eggs before the "
    "centre sets."
)

RECIPE = "\n".join([TITLE, INGREDIENTS, *STEPS, VARIATIONS, TIPS])

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(RECIPE)

if __name__ == "__main__":
    main()
