"""Kongonaphon: a fuzzy insect hunter as small as a mug, hopping after a beetle."""
from _reptile import *

BODY = [(8, 92, 2), (50, 126, 4), (96, 150, 7), (140, 158, 14), (184, 150, 22), (222, 134, 18), (246, 112, 12), (260, 96, 11)]
HEAD = "M-18 -14 C-6 -30 16 -30 32 -20 C46 -14 62 -4 63 4 C62 11 52 12 42 12 C26 14 12 18 -2 17 C-18 14 -26 -2 -18 -14Z"
BUG = line("M-10 6 l-6 9 M0 8 v10 M10 6 l6 9", 2.6, "#5f5747") + '<ellipse rx="17" ry="10" fill="#776c57"/><path d="M-16 -2 C-10 -12 10 -12 15 -4 M0 -10 V9" fill="none" stroke="#554d40" stroke-width="2"/><circle cx="17" cy="1" r="6" fill="#554d40"/>' + line("M20 -3 l8 -7 M21 0 l10 -3", 2, "#554d40")
ART = f"""{ground()}{at(378, 268, -8, BUG, 1.1)}
{limb("af", [(232, 146), (258, 168), (286, 164)], 9, STONE_FAR, 3, 10, 10, 20, INK, 6)}{limb("hf", [(172, 164), (212, 188), (190, 226), (226, 252)], 17, STONE_FAR, 3, 40, 15, 18, INK, 6)}
{fuzz(BODY, 6)}{trunk("body", BODY, marks=stripe(BODY, .5, 9, MARK))}
{limb("a", [(218, 152), (238, 182), (266, 184)], 11, STONE, 3, 14, 11, 20, INK, 6)}{limb("h", [(156, 164), (194, 198), (142, 228), (168, 266)], 22, STONE, 3, 50, 17, 18, INK, 7)}
{at(266, 86, 6, shaded("head", HEAD, *STONE) + line("M61 7 C48 7 32 9 16 12", 2.2) + fangs([(x, 8, 5) for x in (54, 47, 40, 33)], w=2) + eye(18, -9, 7.4) + '<ellipse cx="56" cy="-1" rx="2" ry="1.500" fill="#2f2a1e"/>', 1.12)}
{line("M96 246 q14 10 26 20 M70 262 q12 8 22 16", 4, "#c2baab")}"""
save(__file__, ART)
