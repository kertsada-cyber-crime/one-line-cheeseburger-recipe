"""One-line McDonald's-style cheeseburger recipe.

Writes a single line of at most 160 characters to /output/entry.txt:
a complete, followable recipe for a classic fast-food cheeseburger.
"""

import os

RECIPE = (
    "Smash a thin 80/20 beef patty on a hot griddle, salt, flip, melt "
    "American cheese, then stack on a toasted soft bun with pickles, "
    "diced onion, ketchup, mustard."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
