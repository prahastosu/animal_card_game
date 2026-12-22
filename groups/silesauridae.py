"""Silesaurus: a slender dinosaur cousin on all fours, with a small beak at the tip of its lower jaw."""
from _reptile import *

BODY = [(4, 168, 2), (52, 180, 6), (98, 184, 12), (146, 182, 25), (198, 178, 28), (242, 162, 20), (268, 132, 13), (286, 104, 11), (300, 88, 11)]
HEAD = "M-16 -13 C-4 -26 16 -25 32 -17 C48 -11 62 -4 63 4 C62 9 54 9 46 9 C30 10 12 14 -2 14 C-16 11 -22 -3 -16 -13Z"
FERN = "".join(at(404, 292, a, line("M0 0 C14 -4 34 -6 52 0", 3, "#8c826c") + "".join(f'<path d="M{x} -3 l10 {-w} l2 {w}Z M{x} -2 l10 {w} l2 {-w}Z" fill="#a39982"/>' for x, w in ((8, 9), (18, 10), (28, 9), (38, 6)))) for a in (-150, -120, -88, -58, -30))
ART = f"""{ground(tufts=((22, 30, -7), (36, 42, 4), (50, 26, 9)))}{FERN}
{limb("hf", [(148, 198), (184, 218), (160, 254), (174, 287)], 19, STONE_FAR, 3, 10, 12, 18, INK, 7)}{limb("af", [(240, 180), (252, 218), (262, 252), (262, 286)], 11, STONE_FAR, 4, 14, 9, 18, INK, 5)}
{trunk("body", BODY, marks=rings(BODY, 7, 3, MARK, 8, 60, 1.1, .3))}
{limb("h", [(122, 198), (164, 222), (128, 260), (142, 292)], 25, STONE, 3, 10, 14, 18, INK, 8)}{limb("a", [(220, 186), (226, 226), (238, 260), (232, 292)], 14, STONE, 4, 14, 10, 18, INK, 6)}
{at(304, 78, 8, '' + shaded("head", HEAD, *STONE) + '<path d="M36 7 L61 5 C68 5 66 12 58 13 C50 15 42 13 36 7Z" fill="#665d4b"/>' + line("M62 5 C46 6 30 8 14 10", 2.2) + eye(19, -8, 5.6) + '<ellipse cx="55" cy="-3" rx="2.200" ry="1.500" fill="#2f2a1e"/>', 1.1)}"""
save(__file__, ART)
