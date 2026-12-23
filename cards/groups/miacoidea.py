"""Miacis, a weasel-sized forerunner of cats and dogs, climbing head first down a tree."""
from _mammal import *

TREE = shaded("tree", "M60 -10 H176 C168 70 172 150 178 210 C182 260 192 300 214 350 H20 C44 300 56 250 58 200 C62 130 64 60 60 -10Z", "#b3aa99", "#8c826c", "#665d4b", line("M84 30 v60 M120 10 v50 M146 60 v60 M80 140 v60 M110 170 v50 M96 240 v50 M146 230 v50", 3, "#665d4b"))
BODY = [(196, 74, 21), (194, 108, 29), (200, 150, 29), (212, 190, 25), (228, 216, 19)]
TAIL = [(198, 78, 12), (216, 44, 11), (256, 26, 11), (298, 38, 9), (322, 66, 5)]
grab = lambda n, j, w, t: shaded(n, tube(*[(*p, w * k) for p, k in zip(j, (1, .62, .5))]), *t) + "".join(claw(j[-1][0], j[-1][1] - 5 + i * 5, 168 - i * 12, 15, 2.800) for i in range(3))
ART = f"""{ground()}{TREE}{tailed("tail", TAIL, STONE, rings(TAIL, 8, 4, MARK, 6))}
{grab("hf", [(184, 86), (166, 60), (150, 40)], 14, STONE_FAR)}{grab("af", [(210, 196), (186, 220), (164, 232)], 12, STONE_FAR)}
{trunk("body", BODY, belly=None, marks=stripe(BODY, .55, 8, MARK) + dots(BODY, 6, 3.500, MARK, .05, 4))}
{grab("h", [(192, 92), (208, 128), (168, 118)], 22, STONE)}{grab("a", [(214, 184), (200, 158), (164, 172)], 17, STONE)}
{at(252, 236, 38, ear("e2", -4, -22, 14, 9, 17, tip=.3) + shaded("head", "M-26 -16 C-14 -34 10 -32 26 -20 C42 -10 58 -4 64 4 C66 14 54 18 42 18 C22 24 -6 26 -20 14 C-30 6 -32 -6 -26 -16Z", *STONE, f'<path d="M10 6 C28 -4 50 0 70 6 V30 H-2Z" fill="{CREAM}"/>') + ear("e", -14, -18, -22, 10, 19, tip=.3) + eye(23, -7, 5) + nose(62, 2, 5) + line("M60 11 C50 14 40 13 32 10", 2.200) + whiskers(46, 5, 24, DARK), 1.02)}"""
save(__file__, ART)
