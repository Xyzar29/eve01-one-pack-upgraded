#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes the upgraded instant-noodle recipe to <output dir>/entry.txt.
Python 3.13 standard library only; no network, no secrets.
"""

import os
import sys

RECIPE = """MISO-BUTTER BLACK GARLIC BOWL - one pack chicken instant ramen.
Broth: seasoning sachet + 1 tbsp white miso, 1 tbsp butter, 1 tsp black garlic oil, 1 tsp rice vinegar. Protein: 2 slices Spam, fried crisp. Veg: 1 spring onion, sliced; 40 g sweetcorn. Egg: 1 egg, soft-boiled 6.5 min, halved. Topping: 1 tsp chilli crisp, 1 tsp sesame seeds.
1. Boil 500 ml water; boil the egg 6.5 min, cool, peel. 2. Fry Spam 2 min a side on medium-high. 3. Boil noodles 2 min, drain, keep 150 ml water. 4. Off the heat, whisk miso, butter and seasoning into the 150 ml until glossy. 5. Bowl: noodles, broth, Spam, corn, spring onion, egg, chilli crisp, sesame.
Variations: swap Spam for 80 g prawns, fried 90 sec a side; swap miso for 1 tbsp peanut butter + 1 tsp lime juice.
Tips: cook noodles 30 sec under packet time - they finish in the hot broth; never boil miso, it turns grainy; use 500 ml water, not 600, so the broth stays rich, not dishwater."""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    text = RECIPE.strip() + "\n"
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry length {len(text)} outside 1..1000")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader requires deliverables under /output to be world-readable
    # regardless of the sandbox's umask; set it explicitly on the file only
    # (never on the mounted output directory itself).
    os.chmod(path, 0o644)
    # Read back and confirm the file on disk is byte-for-byte what we meant
    # to write; a silent partial write must fail loudly, not ship.
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        if f.read() != text:
            raise SystemExit("entry.txt read-back mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
