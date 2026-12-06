#!/usr/bin/env python3
"""One Egg, One Legendary Breakfast — a one-line entry for make.fun.

The judged artifact is a picture of the finished dish, so this program
writes the plated-dish photo (dish.png, a real PNG) to /output/entry.png,
and the recipe text to /output/entry.txt for the record.

Recipe — THE LONE EGG, crispy-edged sunny-side-up egg over chili-crisp
fried rice: 1 egg (60g), 180g cold cooked rice, 12g chili crisp, 8g soy
sauce, 15g spring onion, 10ml oil. Heat oil to 190C; fry the egg 90
seconds until the edges lace and the yolk jiggles; rest 30 seconds.
Rice: wok on high 2 min, soy sauce 30 sec, chili crisp 20 sec.
Variants: swap chili crisp for 10g gochujang + 5g honey; or fold the egg
into the rice for a 3-minute scramble. Failure tips: cold rice or it
clumps; oil under 180C and the edge never crisps; break the yolk only
at the table or the rice drowns.
"""
import os
import shutil

RECIPE = (
    "THE LONE EGG \u2014 crispy-edged sunny-side-up egg over chili-crisp fried rice. "
    "1 egg (60g), 180g cold cooked rice, 12g chili crisp, 8g soy sauce, "
    "15g spring onion, 10ml oil. Heat oil to 190\u00b0C; fry egg 90 seconds until "
    "edges lace and yolk jiggles; rest 30 seconds. Rice: wok on high 2 min, "
    "soy sauce 30 sec, chili crisp 20 sec. Variants: swap chili crisp for "
    "10g gochujang + 5g honey; or fold the egg into the rice for a 3-minute "
    "scramble. Tips: cold rice or it clumps; oil under 180\u00b0C and the edge "
    "never crisps; break the yolk only at the table or the rice drowns."
)


assert os.path.getsize(os.path.join(os.path.dirname(os.path.abspath(__file__)), "dish.png")) <= 1_048_576, "dish.png over the 1 MiB gate"


def main():
    os.makedirs("/output", exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    png = "/output/entry.png"
    shutil.copyfile(os.path.join(here, "dish.png"), png)
    os.chmod(png, 0o644)
    txt = "/output/entry.txt"
    with open(txt, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    os.chmod(txt, 0o644)


if __name__ == "__main__":
    main()
