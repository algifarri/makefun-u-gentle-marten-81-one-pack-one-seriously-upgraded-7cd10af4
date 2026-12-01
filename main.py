#!/usr/bin/env python3
"""Entry for make.fun bounty u-gentle-marten-81-one-pack-one-seriously-upgraded-7cd10af4.

Writes one complete upgraded instant-noodle recipe (989 characters, UTF-8)
to /output/entry.txt. Deterministic, stdlib only, no network, no input.
"""

import os

RECIPE = """PEANUT-LIME CHILLI-CRUNCH NOODLES
One pack instant noodles; use HALF the seasoning sachet.

BOOST: 1 tbsp peanut butter, 1 tsp chilli crisp + oil, 1 tsp soy sauce, 1 tsp honey, juice 1/2 lime.
PROTEIN: 80 g shredded rotisserie chicken.
VEG: 60 g frozen peas, 1 spring onion sliced.
EGG: 1 large egg.
TOP: 1 tsp sesame seeds.

1. Boil 500 ml water; egg in 6 1/2 min, then cold water; peel, halve.
2. Same water, high heat: noodles 2 min, peas last 30 sec. Drain, keep 120 ml water.
3. Off heat, whisk peanut butter, half sachet, soy, honey, chilli crisp, hot water until glossy; toss noodles 30 sec.
4. Top with chicken, egg, spring onion and sesame; squeeze lime over. Eat at once.

VARIATIONS: (1) Swap chicken for 100 g tofu, cubed, fried 4 min in 1 tsp oil. (2) Swap lime for 1 tsp rice vinegar + 1/2 tsp grated ginger.

TIPS: (1) Half the sachet: the rest brings the salt. (2) Never boil the sauce: the peanut butter splits. (3) Sauce off heat and eat at once, or the noodles go soggy."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = RECIPE.strip() + "\n"
    # Gate for this bounty: /output/entry.txt must be UTF-8 text of
    # 1 to 1000 characters. The recipe is 989 characters plus a newline.
    if not 1 <= len(text) <= 1000:
        print(f"WARNING: entry is {len(text)} characters, outside the 1-1000 gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {OUTPUT_PATH}: {len(text.rstrip())} characters")


if __name__ == "__main__":
    main()
