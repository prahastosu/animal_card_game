"""Captorhinus: a small early reptile with a wide solid skull and a hooked upper jaw."""
from _reptile import *

BODY = [(10, 260, 2), (54, 268, 7), (102, 260, 14), (154, 248, 25), (212, 244, 28), (262, 236, 24), (290, 222, 21), (304, 214, 20)]
HEAD = "M-28 -20 C-14 -38 14 -40 34 -28 C54 -20 74 -10 78 4 C80 16 76 26 70 28 C64 22 58 18 48 18 C28 22 6 26 -12 24 C-30 18 -36 -4 -28 -20Z"
ART = f"""{ground()}
{limb("af", [(262, 244), (294, 258), (302, 285)], 13, STONE_FAR, 5, 18, 13, 18)}{limb("hf", [(156, 254), (190, 264), (184, 287)], 14, STONE_FAR, 5, 18, 13, 18)}
{trunk("body", BODY, marks=dots(BODY, 6, 3.4, MARK, .5, 8, 62) + dots(BODY, 6, 3.4, MARK, .1, 11, 62))}
{limb("h", [(130, 256), (164, 272), (142, 292)], 17, STONE, 5, 14, 15, 18)}{limb("a", [(238, 250), (270, 268), (254, 292)], 16, STONE, 5, 14, 15, 18)}
{at(316, 204, 2, shaded("head", HEAD, *STONE) + claw(69, 19, 96, 11, 3, "#f6f3ea") + line("M70 18 C50 12 30 14 12 17", 2.4) + eye(28, -13, 6.4) + '<ellipse cx="68" cy="0" rx="2.400" ry="1.800" fill="#2f2a1e"/>', 1.1)}"""
save(__file__, ART)
