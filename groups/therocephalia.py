"""Euchambersia: small, wide-cheeked hunter with ridged fangs, perhaps venomous, and early whiskers."""
from _reptile import *

BODY = [(20, 206, 3), (48, 224, 7), (88, 222, 14), (134, 210, 28), (192, 206, 31), (242, 194, 28), (274, 172, 22), (292, 156, 20)]
HEAD = "M-26 -22 C-14 -42 18 -44 40 -32 C58 -24 74 -10 74 4 C74 14 66 18 54 18 C34 20 14 24 -6 22 C-26 18 -34 -4 -26 -22Z"
JAW = "M-14 12 C10 18 36 16 60 16 C66 24 58 32 46 32 C24 34 0 32 -14 26Z"
ART = f"""{ground()}
{fuzz(BODY, 5)}{limb("hf", [(134, 224), (164, 244), (146, 264), (158, 287)], 20, STONE_FAR, 5, 12, 11, 16)}{limb("af", [(244, 210), (274, 232), (272, 285)], 17, STONE_FAR, 5, 12, 11, 16)}
{trunk("body", BODY, marks=rings(BODY, 7, 3, MARK, 6, 58, 1.1, .1))}
{limb("h", [(110, 224), (142, 250), (116, 270), (128, 292)], 25, STONE, 5, 12, 13, 16)}{limb("a", [(222, 214), (250, 242), (238, 292)], 21, STONE, 5, 12, 13, 16)}
{at(304, 144, 4, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + '<path d="M44 14 C44 26 46 34 44 42 C54 34 58 24 57 13Z" fill="#f6f3ea"/>' + line("M50 18 V32", 1.6, "#c9bfaa") + shaded("head", HEAD, *STONE, '<path d="M12 4 C20 -6 38 -4 44 6 C40 16 22 18 12 4Z" fill="#8c826c"/>') + eye(22, -15, 6.4) + '<ellipse cx="67" cy="-4" rx="3.400" ry="2.600" fill="#2f2a1e"/>' + line("M58 8 L84 16 M57 11 L80 26 M59 5 L88 6", 1.6), 1.12)}"""
save(__file__, ART)
