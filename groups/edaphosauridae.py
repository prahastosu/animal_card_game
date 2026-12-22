"""Edaphosaurus: a plant eater whose sail spines carried little crossbars; small head, wide belly."""
from _reptile import *

BODY = [(8, 280, 3), (56, 264, 9), (104, 242, 17), (158, 220, 37), (222, 214, 42), (280, 212, 32), (314, 200, 19), (332, 194, 16)]
HEAD = "M-16 -13 C-4 -24 16 -24 28 -16 C42 -10 48 -2 45 5 C40 12 26 14 12 15 C-6 16 -18 10 -20 2 C-20 -4 -20 -9 -16 -13Z"
ART = f"""{ground()}
{sail(BODY, lambda t: 128 * (1 - (2 * t - 1) ** 4) * (.82 + .18 * t), 21, 64, ("#c9bfaa", "#ada390", "#8c826c"), MARK, 4, True)}
{limb("hf", [(164, 236), (198, 252), (190, 286)], 18, STONE_FAR, 5, 14, 11, 16)}{limb("af", [(278, 226), (314, 242), (312, 284)], 17, STONE_FAR, 5, 14, 11, 16)}
{trunk("body", BODY)}
{limb("h", [(132, 236), (172, 260), (150, 291)], 23, STONE, 5, 14, 13, 16)}{limb("a", [(258, 232), (294, 252), (274, 291)], 21, STONE, 5, 14, 13, 16)}
{at(336, 188, 6, shaded("head", HEAD, *STONE) + line("M44 5 C32 5 22 7 10 8", 2.2) + eye(16, -7, 4.6) + '<ellipse cx="39" cy="-5" rx="2" ry="1.500" fill="#2f2a1e"/>', 1.12)}"""
save(__file__, ART)
