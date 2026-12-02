#!/usr/bin/env python3
"""One-Pound Banana Cake: writes the recipe to /output/entry.txt.

Classic banana cake built on one pound each of flour, butter, sugar,
eggs and very ripe bananas (454 g each). Deterministic: the same text
on every run, no network, no clock, no randomness.
"""
import os

RECIPE = (
    "One-Pound Banana Cake -- 1 lb (454 g) each of flour, butter, sugar, "
    "eggs, very ripe bananas.\n"
    "Cream butter and sugar until pale, 4 minutes. Beat in eggs one at a "
    "time, then bananas mashed almost liquid. Fold in flour, 1 tsp baking "
    "soda, a pinch of salt -- stop when the last streak vanishes. Preheat "
    "the oven to 350 F (175 C). Butter a 9-inch loaf pan, pour in, bake "
    "60-65 minutes, until the kitchen smells of caramelised banana, a "
    "skewer shows a few moist crumbs, and the top springs back. Cool 15 "
    "minutes in the pan.\n"
    "Variations: brown the butter, fold in 100 g dark chocolate chunks; "
    "or fold in 100 g toasted pecans, drizzle warm salted caramel over "
    "the cooled loaf.\n"
    "Tips: use bananas black-spotted all over -- starch turned to sugar, "
    "crumb stays moist. Never overmix after the flour -- ten extra "
    "strokes toughen the crumb and sink the middle. Rest the batter 10 "
    "minutes -- flour hydrates, banana flavour blooms."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
