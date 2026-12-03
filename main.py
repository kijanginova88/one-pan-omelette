#!/usr/bin/env python3
"""One Pan, One Perfect Omelette.

Writes one complete omelette recipe as plain text to /output/entry.txt:
exact amounts, step-by-step cooking with times and heat, two variations
and three tips for a fluffy, golden omelette that never turns rubbery.
"""

import os

RECIPE = """THE GOLDEN 3-EGG OMELETTE

YOU NEED: 3 large eggs, 1 tbsp butter, 2 tbsp milk, 30 g cheddar, 2 tbsp diced ham, salt, pepper, 1 tsp chives.

1. Whisk the eggs with the milk, salt and pepper for 30 seconds until just mixed - streaks of white are fine.
2. Heat a 20 cm non-stick pan over medium-low. Melt the butter, 30 seconds, until foaming but not brown.
3. Pour in the eggs, stir gently 20 seconds, then stop. Let it set 60-90 seconds until the top is just glossy.
4. Scatter cheddar and ham over one half, fold, slide onto a warm plate, rest 30 seconds.

VARIATIONS
- Mediterranean: swap ham for 30 g feta, a handful of spinach, 2 chopped sun-dried tomatoes.
- Smoky mushroom: saute 4 sliced mushrooms in the butter first, add smoked paprika and Swiss.

TIPS
- Low heat is everything - high heat makes rubber.
- Pull it off the heat slightly underdone - it finishes on the plate.
- Serve at once and never reheat - an omelette waits for no one.
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
