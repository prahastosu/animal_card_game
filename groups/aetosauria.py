"""Desmatosuchus: armour like an armadillo, long curved shoulder spikes, a pig snout for digging."""
from _reptile import *

BODY = [(10, 268, 4), (54, 252, 14), (102, 232, 28), (156, 214, 42), (214, 206, 44), (264, 196, 32), (300, 184, 21), (318, 178, 18)]
HEAD = "M-18 -14 C-6 -26 14 -26 28 -18 C42 -12 52 -10 62 -14 C68 -10 68 -2 62 2 C54 10 42 12 30 13 C14 15 0 17 -10 14 C-24 10 -26 -6 -18 -14Z"
ART = f"""{ground()}
{horn("s0", 288, 176, -88, 58, 11, -10, True)}
{limb("hf", [(150, 232), (182, 252), (174, 286)], 20, STONE_FAR, 5, 12, 12, 15, INK, 8)}{limb("af", [(262, 218), (294, 238), (292, 284)], 18, STONE_FAR, 5, 12, 12, 15, INK, 8)}
{trunk("body", BODY, marks=rings(BODY, 4, 1, MARK, 4, 68, 1.1, -.35) + stripe(BODY, .45, 3, MARK) + stripe(BODY, 0, 3, MARK), low=1.1)}
{"".join(at(x, y, a, '<path d="M-5 -6 L10 0 L-5 6Z" fill="#776c57"/>') for x, y, a in ((112, 254, 140), (138, 250, 130), (164, 250, 120), (192, 250, 112), (220, 246, 104)))}
{limb("h", [(118, 236), (156, 256), (134, 292)], 25, STONE, 5, 12, 14, 15, INK, 9)}{limb("a", [(238, 224), (272, 248), (254, 292)], 23, STONE, 5, 12, 14, 15, INK, 9)}
{horn("s3", 214, 176, -122, 32, 7, -5)}{horn("s1", 262, 192, -112, 84, 13, -16)}
{at(322, 172, 12, shaded("head", HEAD, *STONE) + line("M58 4 C44 6 30 5 14 8", 2.4) + eye(18, -9, 4.8) + '<ellipse cx="59" cy="-7" rx="2.400" ry="2" fill="#2f2a1e"/>', 1.1)}"""
save(__file__, ART)
