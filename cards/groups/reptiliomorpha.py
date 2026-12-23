"""Diadectes browsing on ferns: one of the first big plant eaters on land, barrel-bodied and slow."""
from _fish import *

P = [(26, 262, 6), (76, 234, 20), (130, 194, 44), (200, 176, 58), (264, 172, 44), (306, 168, 29)]
frond_ = lambda x, h, d: at(x, 300, 0, line(f"M0 0 C{d * 4} {-h * .5:.0f} {d * 12} {-h * .8:.0f} {d * 34} {-h}", 5, "#8c826c") + "".join(leaf(d * (2 + i * i * .8), -h * (.2 + i * .12), -90 + k * 66, .5, "#a39982", "#776c57") for i in range(6) for k in (-1, 1)))
ART = f"""{frond_(420, 170, -1)}{frond_(440, 130, -1)}{ground(tufts=((22, 30, -7), (36, 42, 4), (50, 26, 9)))}
{limb("af", [(278, 196), (302, 240), (296, 284)], 25, STONE_FAR, 5, 14, 12, 18, DARK, 6)}{limb("lf", [(156, 212), (186, 246), (176, 286)], 26, STONE_FAR, 5, 14, 12, 18, DARK, 6)}
{trunk("body", P, STONE, CREAM, rings(P, 6, 2, MARK, 12, 44, top=1.1, bottom=.35), low=.98, deep=.48)}
{limb("l", [(116, 206), (100, 250), (118, 290)], 34, STONE, 5, 12, 14, 18, INK, 7)}{limb("a", [(244, 200), (260, 246), (246, 290)], 32, STONE, 5, 12, 14, 18, INK, 7)}
{shaded("jaw", tube((312, 186, 18), (346, 192, 13), (366, 188, 8)), "#968b75", "#857b67", "#665d4b")}{shaded("head", "M286 146 C302 122 340 118 364 134 C382 146 386 164 376 176 C352 184 320 194 298 190 C280 180 276 162 286 146Z", *STONE, line("M312 128 C304 142 304 158 312 170", 3))}{fangs([(368, 176, 7), (358, 179, 7), (348, 182, 7)], w=3)}{eye(332, 146, 7)}<circle cx="368" cy="150" r="2.6" fill="{INK}"/>{leaf(372, 184, 20, .7, "#a39982", "#776c57")}"""
save(__file__, ART)
