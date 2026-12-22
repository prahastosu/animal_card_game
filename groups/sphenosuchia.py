"""Terrestrisuchus: a crocodile cousin the size of a cat, on greyhound legs, at full run."""
from _reptile import *

BODY = [(4, 122, 2), (50, 146, 5), (96, 160, 9), (142, 162, 16), (188, 156, 21), (232, 142, 18), (262, 118, 12), (282, 102, 11)]
HEAD = "M-14 -11 C-2 -22 16 -22 30 -14 C48 -8 74 -4 84 2 C88 8 82 12 72 11 C52 11 26 14 4 15 C-14 12 -22 -2 -14 -11Z"
ART = f"""{ground()}
{limb("hf", [(148, 172), (184, 196), (196, 240), (226, 262)], 14, STONE_FAR, 4, 40, 13, 16, INK, 6)}{limb("af", [(236, 154), (240, 192), (214, 222), (190, 224)], 11, STONE_FAR, 4, 150, 11, 16, INK, 6)}
{scutes(BODY, 4, 68, 3, 6, 5)}{trunk("body", BODY)}
{limb("h", [(132, 172), (118, 210), (74, 230), (48, 272)], 18, STONE, 4, 96, 14, 15, INK, 6)}{limb("a", [(222, 158), (262, 184), (302, 216), (328, 254)], 14, STONE, 4, 40, 13, 16, INK, 6)}
{at(286, 92, 4, shaded("head", HEAD, *STONE) + line("M84 7 C62 8 38 9 16 11", 2.2) + fangs([(x, 8, 5) for x in range(40, 82, 8)], w=2) + eye(20, -7, 5.4) + '<ellipse cx="77" cy="1" rx="2.200" ry="1.500" fill="#2f2a1e"/>', 1.08)}
{line("M14 200 H52 M4 222 H34 M96 262 H132", 4, "#c2baab")}"""
save(__file__, ART)
