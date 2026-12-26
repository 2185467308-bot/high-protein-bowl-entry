"""Write one vivid five-minute high-protein snack bowl recipe.

Candidate notes (gate: one line, 1-180 characters):
Gemini drafted ten candidates. The peanut-butter banana yogurt bowl was
craving-friendly but familiar; the cheesy microwave egg and black bean
bowl was hot and crunchy but needed 191 characters once quantities and
timing made its protein claim credible; the chocolate cottage-cheese
whip needed a blender. The spicy tuna bowl won: canned tuna plus Greek
yogurt gives roughly 31g protein before any base, it needs no cooking,
and creamy/fiery/crunchy is a strong flavour contrast. Its first form
(Gemini's, 133 characters) is the starting point for revision below.
"""

import os

RECIPE = "Heat leftover rice, pile on canned tuna mashed with Greek yogurt, sriracha and soy, then cool cucumber, scallion and crushed peanuts: creamy, fiery, crunchy, ~35g protein in 4 min"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
