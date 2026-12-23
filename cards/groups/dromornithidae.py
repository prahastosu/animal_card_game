"""Dromornis bending down to drink: one of the largest birds ever, goose-like head on a thick neck."""
from _feather import *

BODY = [(74, 142, 28), (116, 120, 58), (178, 122, 66), (228, 142, 44)]
NECK = [(222, 146, 34), (268, 164, 22), (300, 204, 18), (318, 240, 16)]
leg = lambda n, h, k, a, t, w, fa: shaded(n, tube((*h, w), (*k, w * .6), (*a, w * .32), (*t, w * .28)), *(STONE_FAR if fa else STONE)) + at(*t, 0, "".join(f'<path d="{tube((0, 0, 8), (dx * .5, 4, 7.5), (dx, 7, 6))}" fill="{c}"/>' for dx, c in ((-14, DARK), (38, DARK), (28, MARK))))
ART = f"""{ground(tufts=((22, 30, -7), (36, 42, 4), (50, 26, 9)))}<path d="M300 296 C330 284 400 286 460 288 V340 H312 C294 320 290 304 300 296Z" fill="#dedad2"/>{line("M340 306 h50 M370 320 h50", 3, "#f9f8f5")}
{leg("lf", (176, 160), (206, 212), (188, 250), (202, 287), 30, 1)}
{feathers(80, 138, 134, 196, 7, 46, 19)}{puff(BODY, STONE, 9)}{line("M112 84 q-20 20 -20 46 M146 72 q-24 26 -20 60 M182 74 q-20 26 -14 56 M120 136 q-12 18 -6 36 M154 142 q-12 18 -6 34", 3.400, MARK)}
{leg("l", (138, 164), (170, 220), (142, 256), (150, 290), 38, 0)}{folded("w", 216, 128, -22, 72, 36, STONE, STONE_FAR, 4)}
{puff(NECK, STONE, 5, name="neck")}
{at(330, 250, 48, shaded("low", "M8 8 C28 12 46 14 62 16 C66 22 60 28 52 27 C34 30 14 28 -4 22Z", "#968b75", "#857b67", "#665d4b") + shaded("up", "M4 -26 C28 -30 60 -14 70 6 C72 14 68 18 60 16 C42 12 22 12 0 14Z", *HORN, line("M28 -12 q8 -3 14 2", 3.400, "#5f5747")) + shaded("head", "M-26 -2 C-28 -26 -4 -32 10 -26 C18 -18 18 2 10 16 C-2 24 -22 20 -26 -2Z", *STONE) + eye(0, -10, 5))}"""
save(__file__, ART)
