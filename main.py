"""Write a short vanilla-coffee room scent recipe to /output/entry.txt."""

import os

ENTRY = """Velvet Espresso Simmer
Need: 750 ml water; 3 tbsp coarse-ground dark-roast coffee; 1 vanilla bean, split and scraped; 1 tsp cocoa powder; 1 tsp brown sugar; 2 strips dried orange peel; 1 green cardamom pod, cracked; 1/2 cinnamon stick.
1. Warm coffee, orange, cardamom and cinnamon in a dry pan on low heat for 60 seconds, stirring until fragrant; do not scorch.
2. Add water, cocoa, sugar, vanilla pod and seeds. Heat to the barest simmer: tiny bubbles, never a boil.
3. Simmer uncovered 45-60 minutes, attended, adding 100 ml hot water every 20 minutes. Strain, chill, re-simmer once next day.
Scent: plush vanilla balanced with dark espresso, cocoa smoothing the edges, orange lifting the top, warm spice underneath, like a hotel lounge at dusk. Room scent only; do not drink or put on skin.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
