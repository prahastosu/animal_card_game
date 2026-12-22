"""Simosuchus: a plant-eating crocodile cousin with a flat pug face, short tail and armour all over."""
from _reptile import *

BODY = [(56, 262, 4), (84, 246, 15), (124, 226, 33), (178, 212, 44), (234, 208, 42), (278, 198, 33), (304, 188, 27)]
HEAD = "M-28 -20 C-20 -40 6 -46 30 -40 C44 -38 52 -28 54 -14 C58 0 60 18 54 28 C46 34 30 30 18 30 C2 32 -16 30 -26 22 C-36 10 -34 -8 -28 -20Z"
ART = f"""{ground()}
{limb("hf", [(162, 230), (192, 252), (184, 286)], 19, STONE_FAR, 4, 12, 12, 16, INK, 8)}{limb("af", [(272, 220), (302, 240), (302, 284)], 18, STONE_FAR, 5, 12, 12, 16, INK, 8)}
{scutes(BODY, 4, 58, 3, 8, 6)}{trunk("body", BODY, marks="".join(dots(BODY, 4, 3.6, MARK, o, 8 + i * 2, 58, 1.5) for i, o in enumerate((.6, .25, -.1))))}
{limb("h", [(134, 234), (168, 256), (146, 292)], 25, STONE, 4, 12, 14, 16, INK, 9)}{limb("a", [(248, 226), (282, 250), (264, 292)], 23, STONE, 5, 12, 14, 16, INK, 9)}
{at(320, 178, 0, shaded("head", HEAD, *STONE) + line("M57 18 C44 14 32 16 18 20", 2.6) + eye(24, -18, 6.4) + '<ellipse cx="50" cy="-14" rx="2.600" ry="3.400" fill="#2f2a1e"/>' + spots([(-8, -22, 3), (2, -30, 3), (-14, -8, 3), (-4, -10, 3), (6, 2, 3)]), 1.12)}"""
save(__file__, ART)
