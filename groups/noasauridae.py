"""Masiakasaurus: a small hunter whose front teeth stick out forward."""
from _card import STONE, ground, save, shaded
from _theropod import arm, at, bands, body, eye, leg, line

BODY = [(30, 74, 1.5), (74, 104, 5), (124, 132, 10), (172, 152, 21), (218, 164, 24), (258, 166, 19), (288, 154, 12), (308, 138, 11)]
HEAD = "M-10 -12 C6 -24 30 -24 48 -16 C64 -10 78 -4 86 2 C90 7 86 11 80 11 C56 12 34 15 14 18 C-6 18 -14 4 -10 -12Z"
JAW = "M0 14 C24 18 52 15 78 12 C80 18 74 25 62 27 C40 30 14 28 2 24Z"


def peg(x, y, rot, length):
    return at(x, y, rot, f'<path d="M0 -3.600 L{length} 0 L0 3.600Z" fill="#fbf8f0" stroke="#5f5747" stroke-width="1.200" stroke-linejoin="round"/>')


pegs = "".join(peg(*p) for p in ((82, 7, 8, 20), (76, 9, 38, 15), (66, 11, 66, 10), (54, 12, 80, 8), (74, 21, -14, 22), (66, 18, -44, 14), (54, 19, -66, 9)))
ART = f"""{ground()}
{leg("far", (206, 170), (236, 206), (216, 248), (244, 287), 18, far=True)}
{arm("arm2", (262, 182), (270, 202), (290, 208), 6, 3, reach=7, nail=6, far=True)}
{body("body", BODY, bands([(70, 98, 12, 3.5), (92, 108, 14, 4), (114, 117, 18, 4), (138, 126, 22, 5), (162, 132, 24, 5), (188, 136, 26, 5), (214, 140, 26, 5), (240, 144, 24, 5), (264, 144, 20, 4)]))}
{leg("near", (180, 160), (204, 206), (170, 246), (182, 287), 21)}
{at(306, 132, 10, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + pegs + shaded("head", HEAD, *STONE, line("M-4 0 C14 -6 44 -4 70 2", 5, "#776c57")) + line("M80 11 C60 12 40 13 26 15") + eye(28, -10, 6) + '<ellipse cx="78" cy="2" rx="2.500" ry="1.600" fill="#2f2a1e"/>', 1.08)}
{arm("arm", (252, 184), (254, 206), (274, 216), 7, 3, reach=8, nail=7)}"""
save(__file__, ART)
