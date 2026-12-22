"""Moschops: thick-skulled head butter, shoulders far higher than the hips."""
from _reptile import *

BODY = [(38, 262, 4), (64, 242, 12), (104, 226, 34), (166, 196, 56), (228, 170, 66), (276, 152, 48), (308, 142, 34)]
HEAD = "M-28 -20 C-26 -44 -2 -58 18 -50 C34 -44 38 -32 48 -18 C60 -4 72 6 70 18 C66 30 46 32 28 32 C6 34 -18 32 -26 18 C-32 6 -32 -8 -28 -20Z"
ART = f"""{ground()}
{limb("hf", [(140, 232), (156, 258), (148, 286)], 25, STONE_FAR, 5, 8, 12, 14, INK, 7)}{limb("af", [(274, 202), (308, 230), (300, 284)], 28, STONE_FAR, 5, 8, 12, 14, INK, 7)}
{trunk("body", BODY, low=1.0)}
{limb("h", [(108, 232), (130, 262), (112, 292)], 31, STONE, 5, 8, 14, 14, INK, 8)}{limb("a", [(248, 206), (290, 238), (268, 292)], 36, STONE, 5, 8, 14, 14, INK, 8)}
{at(324, 136, 10, shaded("head", HEAD, *STONE, line("M-14 -34 C4 -42 22 -38 34 -26", 3, MARK)) + line("M70 15 C54 14 40 16 26 20", 2.8) + teeth(66, 15, 44, 15, 4, 7) + eye(28, -12, 5.2) + '<ellipse cx="60" cy="2" rx="3" ry="2.200" fill="#2f2a1e"/>', 1.08)}"""
save(__file__, ART)
