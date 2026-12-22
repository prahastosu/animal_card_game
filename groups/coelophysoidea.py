"""Coelophysis running: whip-thin, long neck, narrow head."""
from _card import STONE, ground, save, shaded
from _theropod import arm, at, bands, body, eye, leg, line

BODY = [(8, 104, 1.5), (60, 118, 4), (120, 132, 8), (175, 142, 16), (220, 148, 20), (262, 142, 16), (290, 122, 9), (308, 96, 7), (328, 78, 6.5), (344, 74, 7)]
HEAD = "M-8 -10 C8 -20 26 -22 40 -18 C62 -13 84 -7 98 -1 C102 2 101 7 96 8 C70 11 40 14 16 14 C0 14 -10 6 -8 -10Z"

ART = f"""{ground()}
{leg("far", (194, 150), (196, 198), (146, 212), (118, 246), 17, far=True, rot=65)}
{arm("arm2", (258, 154), (266, 178), (288, 184), 6, rot=20, reach=9, nail=7, far=True)}
{body("body", BODY, bands([(x, y, 16, 4) for x, y in ((84, 122), (108, 124), (132, 126), (156, 124), (180, 124), (204, 126), (228, 128), (250, 126))]))}
{leg("near", (190, 146), (236, 184), (214, 232), (246, 286), 18)}
{at(346, 72, 6, shaded("head", HEAD, *STONE, line("M-4 -2 C16 -8 36 -4 60 -3", 5, "#776c57")) + line("M95 4 C70 6 46 7 30 4") + eye(24, -9, 5) + '<ellipse cx="88" cy="-2" rx="2.500" ry="1.500" fill="#2f2a1e"/>', .86)}
{arm("arm", (252, 154), (256, 182), (278, 194), 7, rot=30, reach=10, nail=8)}"""
save(__file__, ART)
