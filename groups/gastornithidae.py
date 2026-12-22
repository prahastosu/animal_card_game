"""Gastornis calling: enormous parrot-like beak, tiny wings, tree-trunk legs."""
from _feather import *

BODY = [(94, 182, 26), (134, 164, 54), (190, 156, 60), (238, 136, 44), (264, 108, 34)]
leg = lambda n, h, k, a, t, w, fa: shaded(n, tube((*h, w), (*k, w * .6), (*a, w * .34), (*t, w * .3)), *(STONE_FAR if fa else STONE)) + at(*t, 0, "".join(f'<path d="{tube((0, 0, 8), (dx * .5, 4, 7), (dx, 7, 5))}" fill="{c}"/>' + claw(dx + (2 if dx > 0 else -2), 7, 14 if dx > 0 else 166, 11, 3.600) for dx, c in ((-20, DARK), (42, DARK), (32, MARK))))
ART = f"""{ground()}
{leg("lf", (190, 180), (222, 222), (200, 256), (212, 287), 32, 1)}
{feathers(100, 178, 150, 204, 7, 44, 17)}
{puff(BODY, STONE, 8, f'<path d="{tube((120, 212, 12), (190, 212, 24), (250, 178, 20), (290, 130, 12))}" fill="{CREAM}"/>')}
{leg("l", (156, 184), (190, 232), (164, 262), (170, 290), 39, 0)}
{folded("w", 226, 150, -14, 78, 40, STONE, STONE_FAR, 4)}
{at(286, 90, 6, shaded("low", "M10 14 C34 26 58 40 78 56 C84 64 76 70 66 68 C40 66 14 58 -8 42Z", "#968b75", "#857b67", "#665d4b") + '<path d="M8 10 L96 20 L74 58 C52 44 28 28 8 10Z" fill="#4a4030"/>' + shaded("up", "M2 -42 C40 -58 90 -44 106 -6 C112 12 108 30 100 40 C92 24 80 16 62 16 C40 16 20 18 -2 20Z", *HORN, line("M30 -22 q8 -4 14 0", 4, "#5f5747")) + shaded("head", "M-44 -4 C-44 -36 -12 -50 8 -42 C20 -36 22 -6 12 16 C0 36 -28 40 -40 24 C-44 14 -44 6 -44 -4Z", *STONE) + eye(-4, -14, 6))}"""
save(__file__, ART)
