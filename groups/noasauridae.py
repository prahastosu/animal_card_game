"""Masiakasaurus: a small hunter whose front teeth stick out forward."""
from _card import STONE, ground, save, shaded
from _theropod import arm, at, bands, body, eye, leg, line

BODY = [(30, 74, 1.5), (74, 104, 5), (124, 132, 10), (172, 152, 21), (218, 164, 24), (258, 166, 19), (288, 154, 12), (308, 138, 11)]
HEAD = "M-10 -12 C6 -24 30 -24 48 -16 C64 -10 78 -4 86 2 C90 7 86 11 80 11 C56 12 34 15 14 18 C-6 18 -14 4 -10 -12Z"
JAW = "M0 6 C24 10 50 10 72 12 C80 13 80 21 72 24 C50 28 18 24 0 18Z"


def tooth(x, y, rot, length, w=3.2):
    """Curved cone; its root is hidden behind the jaw drawn after it."""
    return at(x, y, rot, f'<path d="M-6 {-w} Q{length * .6:.1f} {-w} {length} {w * .5} Q{length * .5:.1f} {w * 1.1:.1f} -6 {w}Z" fill="#f4efe3" stroke="#8c826c" stroke-width="1"/>')


lower = "".join(tooth(*t) for t in ((57, 13, -66, 8), (65, 13, -50, 9), (72, 14, -26, 13), (74, 18, -4, 15)))
upper = "".join(tooth(*t) for t in ((50, 11, 82, 6), (59, 10, 76, 7), (68, 9, 66, 7), (78, 7, 38, 12)))
ART = f"""{ground()}
{leg("far", (206, 170), (236, 206), (216, 248), (244, 287), 18, far=True)}
{arm("arm2", (262, 182), (270, 202), (290, 208), 6, 3, reach=7, nail=6, far=True)}
{body("body", BODY, bands([(70, 98, 12, 3.5), (92, 108, 14, 4), (114, 117, 18, 4), (138, 126, 22, 5), (162, 132, 24, 5), (188, 136, 26, 5), (214, 140, 26, 5), (240, 144, 24, 5), (264, 144, 20, 4)]))}
{leg("near", (180, 160), (204, 206), (170, 246), (182, 287), 21)}
{at(300, 126, 6, f'<path d="M14 8 L82 6 L74 20 L14 18Z" fill="#4a4336"/>' + at(0, 9, 2, lower + shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b")) + upper + shaded("head", HEAD, *STONE, line("M-4 0 C14 -6 44 -4 70 2", 5, "#776c57")) + line("M80 10 C60 11 40 12 24 14") + eye(28, -10, 6) + '<ellipse cx="78" cy="2" rx="2.500" ry="1.600" fill="#2f2a1e"/>', 1.24)}
{arm("arm", (252, 184), (254, 206), (274, 216), 7, 3, reach=8, nail=7)}"""
save(__file__, ART)
