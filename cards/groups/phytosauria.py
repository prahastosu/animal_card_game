"""Rutiodon: looks like a crocodile, but its nostrils sit on a bump right in front of the eyes."""
from _reptile import *

BODY = [(6, 262, 3), (54, 256, 10), (100, 246, 19), (150, 236, 31), (204, 232, 33), (248, 226, 27), (276, 216, 22)]
SKULL = "M-22 -14 C-8 -28 10 -30 22 -28 C28 -36 44 -36 48 -24 C56 -14 70 -8 90 -6 L142 -4 C152 -4 156 4 152 12 C146 16 142 10 136 8 C100 8 50 10 8 14 C-18 14 -32 0 -22 -14Z"
JAW = "M-14 8 C20 8 90 8 142 9 C148 12 146 18 138 18 C96 20 30 24 -6 22 C-18 20 -22 12 -14 8Z"
ART = f"""{ground()}
{limb("hf", [(150, 246), (182, 260), (176, 287)], 16, STONE_FAR, 5, 14, 12, 16)}{limb("af", [(254, 238), (286, 254), (290, 285)], 15, STONE_FAR, 5, 14, 12, 16)}
{scutes(BODY, 4, 62, 3, 9, 6)}{trunk("body", BODY, marks=dots(BODY, 5, 4, MARK, .5, 14, 60, 1.5) + dots(BODY, 5, 4, MARK, .1, 16, 58, 1.5))}
{limb("h", [(122, 248), (158, 266), (136, 292)], 20, STONE, 5, 14, 14, 16)}{limb("a", [(230, 242), (264, 262), (246, 292)], 19, STONE, 5, 14, 14, 16)}
{at(286, 206, 0, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + shaded("head", SKULL, *STONE) + fangs([(148, 13, 10), (138, 9, 9)] + [(x, 9, 7) for x in range(36, 134, 11)], w=2.4) + fangs([(x, 10, -5) for x in range(42, 132, 11)], w=2.2) + eye(16, -18, 5) + '<ellipse cx="36" cy="-30" rx="5" ry="2.200" fill="#2f2a1e"/>')}"""
save(__file__, ART)
