#!/usr/bin/env python3
"""Beef Rendang (Rendang Daging Sapi, Padang) — make.fun entry.

Writes one concrete Indonesian recipe to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR). Text only; nothing is cooked.

The dish: beef chuck simmered in coconut milk and chilli-spice paste
until the oil splits and the sauce fries dark and sticky around the
meat — the Padang slow-reduction technique called merendang, kalio
(wet, 2 h) to rendang (dry, 4 h). Day 2 and Day 3 are part of the
recipe: rendang rests overnight and peaks on the third day.
"""
import os
import sys

TITLE = "RENDANG DAGING SAPI MINANG \u2014 PECAH MINYAK, MAHOGANY GLAZE"

HOOK = (
    "Beef, coconut milk, spice paste, simmered till the sauce "
    "fries dark and smells of toasted coconut "
    "\u2014 lemongrass, galangal."
)

INGREDIENTS = (
    "INGREDIENTS: 1 kg beef chuck, in 4 cm cubes; 1000 ml thick coconut milk; "
    "2 lemongrass, bruised; 3 kaffir lime leaves; 15 g galangal; 1 turmeric leaf; "
    "2 tbsp tamarind water; 1 tbsp palm sugar; 1 tsp salt."
)

BUMBU = (
    "BUMBU: 30 g dried chillies, 60 g shallots, 20 g garlic, 15 g ginger, "
    "10 g turmeric, 1 tsp coriander, 1/2 tsp cumin, blended smooth, 60 ml water."
)

STEPS = [
    "1. Bumbu, milk, aromatics in the pot; simmer 5 min till fragrant.",
    "2. Beef in; coat in the paste 3 min.",
    "3. Simmer low (85\u201390\u00b0C), lid ajar, 2 h \u2014 a lazy bubble \u2014 kalio: wet and golden. Stir every 20 min.",
    "4. Low 2 h more, stir every 5 min: oil splits, paste fries in it, sauce turns a mahogany glaze. Fork-tender \u2014 rendang.",
]

DAYS = "DAY 2: rest overnight, reheat 30 min. DAY 3: best."

TIP = (
    "TIP: oil not split by hour 3? Heat too low or milk too thin \u2014 raise "
    "heat 30 min. Never add water."
)


def build_recipe():
    return "\n".join([TITLE, HOOK, INGREDIENTS, BUMBU, "", *STEPS, DAYS, TIP])


def assert_gate(text):
    # Sealed gate: /output/entry.txt is UTF-8 text of 1 to 1000 characters.
    if len(text) < 1 or len(text) > 1000:
        raise SystemExit(f"gate: recipe is {len(text)} chars, must be 1-1000")
    if not text.strip():
        raise SystemExit("gate: recipe is blank")


def main():
    text = build_recipe()
    assert_gate(text)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt: {len(text)} chars, {len(text.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
