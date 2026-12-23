"""Daeodon trotting up with its huge jaws agape: bony cheek flanges, chin knobs, slim running legs."""
from _mammal import *

BODY = [(84, 172, 30), (126, 158, 42), (184, 146, 52), (238, 130, 58), (276, 136, 44)]
JAW = "M-20 14 C8 24 40 40 72 58 C80 66 74 76 64 74 C56 82 48 76 46 70 C36 70 20 62 10 58 C2 64 -8 58 -8 50 C-22 44 -32 32 -30 20Z"
ART = f"""{ground()}
{tailed("tail", [(62, 156, 7), (40, 172, 5), (30, 194, 4)])}{line("M30 190 l-6 16 M31 192 l0 18", 3.500, DARK)}
{hoof("hf", [(112, 184), (142, 222), (118, 250), (144, 276)], 21, STONE_FAR, colour=DARK, rot=22)}{hoof("af", [(262, 164), (304, 204), (318, 236), (300, 256)], 20, STONE_FAR, colour=DARK, rot=44)}
{crest(BODY, 13, 5, MARK, 18, None, 1, -36)}{trunk("body", BODY)}
{hoof("h", [(94, 180), (112, 228), (78, 252), (66, 282)], 33, STONE, colour=INK, rot=26)}{hoof("a", [(242, 156), (256, 222), (248, 256), (252, 287)], 30, STONE, colour=INK)}
{at(306, 112, -6, ear("e2", -20, -30, 4, 8, 17, tip=.4) + shaded("jaw", JAW, *STONE_FAR) + '<path d="M-10 14 L88 8 L68 62 C40 44 14 28 -10 14Z" fill="#4a4030"/>' + fangs([(24, 38, -9), (36, 45, -9), (62, 60, -19)]) + shaded("head", "M-44 -10 C-42 -36 -14 -42 10 -30 C34 -24 62 -26 92 -18 C106 -12 106 6 94 12 C66 18 40 16 18 20 C-8 32 -46 22 -44 -10Z", *STONE) + fangs([(28, 15, 8), (40, 14, 8), (52, 13, 8), (82, 11, 19)]) + shaded("flange", "M-8 -4 C8 -10 26 -4 24 8 C20 20 14 36 2 44 C-8 34 -16 10 -8 -4Z", *STONE) + ear("e", -32, -26, -20, 9, 20, tip=.4) + eye(10, -16, 4.600) + '<ellipse cx="96" cy="-6" rx="4" ry="5" fill="#2f2a1e"/>', 1.0)}"""
save(__file__, ART)
