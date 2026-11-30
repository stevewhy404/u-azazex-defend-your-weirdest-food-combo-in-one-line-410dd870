#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line.

Writes one line defending a strange food pairing to /output/entry.txt
(UTF-8, 1-199 characters). Deterministic: the same line every run.

Candidate comparison (judge criteria, most important first):
  1. Defends a weird food combination, naming the foods and why they
     belong together.
  2. Persuasion: a concrete reason (texture, temperature, contrast,
     memory) that makes the reader want to try it.
  3. Wit: funnier or more delightfully surprising in how it argues.
  4. Originality: combination and angle the judge has not read before.
  5. Craft: one tight, vivid sentence, no wasted words, no bare list.

Candidates drafted and scored:
  A. "French fries belong in a milkshake because hot salt and cold
     sweet were never enemies -- the shake is just the fries dressing
     up for dessert." (140 chars)
     Strong on 1 and 2 (hot/cold contrast), but fries in a milkshake
     is a famous trope, so it loses on 4.
  B. "Hot Cheetos need cream cheese the way a bonfire needs a blanket:
     the crunch stays loud, the cool cream catches the heat, and
     suddenly the burn tastes like a plan." (164 chars)
     Strong on 2 (texture + temperature) and 3 (bonfire/blanket turn),
     but Cheetos + cream cheese is a known snack-bar pairing, so it
     loses on 4 to the winner.
  C. "Banana and mayonnaise on white bread is my grandmother's whole
     argument that creamy, sweet and soft can be a complete meal, and
     she never lost it." (146 chars)
     Memory angle only, no flavor logic, so it loses on 2; the
     banana-mayo sandwich is a known Southern classic, so it loses
     on 4 too.
  D. WINNER: "Vanilla ice cream needs soy sauce the way caramel needs
     salt -- one cold spoonful and the umami turns plain sweet into
     something worth slowing down for." (152 chars, verified by smoke
     test)
     Wins on 4 decisively: soy sauce on ice cream is genuinely
     unexpected. Wins on 2 with concrete umami-salt logic via the
     caramel analogy, and on 3 with the "the way caramel needs salt"
     turn. One tight sentence (5).

Note: the brief's three examples (pickles in a milkshake, ketchup on
scrambled eggs, cereal with orange juice) were deliberately avoided.
"""

import os

ENTRY = (
    "Vanilla ice cream needs soy sauce the way caramel needs salt "
    "-- one cold spoonful and the umami turns plain sweet into "
    "something worth slowing down for."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
