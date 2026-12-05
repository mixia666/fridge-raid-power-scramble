"""Write one student breakfast recipe to /output/entry.txt.

Ten minutes, one pan, basic-fridge ingredients: a cheesy egg
scramble on toast with Greek yogurt, amounts, numbered steps
and protein per serving."""

import os
import sys

# The entry text, written exactly as shown: no trailing newline,
# no extra whitespace, deterministic on every run.
TEXT = 'The 10-Minute Fridge-Raid Power Scramble — 32g protein, one pan, about $2 a plate.\n\nIngredients (1 serving): 2 eggs, 100g Greek yogurt, 1 slice bread, 30g cheddar, a handful of frozen spinach, 1 tsp butter, salt, pepper, chilli flakes.\n\n1. Melt the butter in a pan on medium heat; add the spinach and cook 1 min until wilted.\n2. Beat the eggs with a pinch of salt and pepper, pour in, and stir gently for 2 min.\n3. Fold in the cheddar until just melted, then slide the scramble onto the toast.\n4. Spoon the yogurt on the side, scatter chilli flakes, eat standing up.\n\n32g protein per serving. Swap spinach for frozen peas or sweetcorn, cheddar for any cheese that melts.'

FALLBACK_TARGET = "/output/entry.txt"


def check_text(text):
    assert text.strip(), "entry must not be blank"
    assert 1 <= len(text) <= 1000, "entry must be 1 to 1000 characters"


def destination(arguments):
    return arguments[1] if len(arguments) > 1 else FALLBACK_TARGET


def store(target, text):
    folder = os.path.dirname(os.path.abspath(target))
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "wb") as handle:
        handle.write(text.encode("utf-8"))
    os.chmod(target, 0o644)


def run():
    check_text(TEXT)
    store(destination(sys.argv), TEXT)


if __name__ == "__main__":
    run()
