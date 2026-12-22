"""Hyperodapedon: a pig-shaped plant eater with a hooked beak and very wide cheeks."""
from _reptile import *

BODY = [(26, 270, 4), (62, 250, 14), (106, 226, 33), (164, 206, 48), (226, 204, 48), (276, 200, 36), (302, 192, 29)]
HEAD = "M-34 -14 C-28 -36 -4 -44 18 -36 C40 -28 58 -12 66 8 C70 22 68 34 62 40 C56 34 54 28 46 26 C34 34 10 38 -14 34 C-34 28 -40 6 -34 -14Z"
ART = f"""{ground()}
{limb("hf", [(142, 230), (172, 254), (164, 286)], 21, STONE_FAR, 5, 12, 12, 15, INK, 10)}{limb("af", [(272, 222), (304, 240), (302, 284)], 20, STONE_FAR, 5, 12, 12, 15, INK, 9)}
{trunk("body", BODY, marks=rings(BODY, 8, 3, MARK, 10, 60, 1.1, .3))}
{limb("h", [(112, 232), (148, 258), (128, 292)], 27, STONE, 5, 12, 14, 15, INK, 13)}{limb("a", [(248, 228), (286, 250), (264, 292)], 25, STONE, 5, 12, 14, 15, INK, 10)}
{at(322, 180, 4, shaded("head", HEAD, *STONE, '<path d="M38 -30 C54 -10 38 12 54 44 H80 V-20Z" fill="#d6cdb9"/><path d="M-30 6 C-20 -6 2 -4 8 8 C6 22 -20 26 -30 16Z" fill="#8c826c"/>') + line("M52 26 C40 22 28 22 14 24", 2.6) + eye(24, -16, 6) + '<ellipse cx="52" cy="-4" rx="2.600" ry="2" fill="#2f2a1e"/>', 1.08)}"""
save(__file__, ART)
