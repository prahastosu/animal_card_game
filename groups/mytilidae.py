"""Blue mussels lashed to a rock with threads tougher than tendon."""
from _soft import *

BLU = ("#9ab4e6", "#33456f", "#1d2745")


def mussel(n, x, y, r, s, open_=False):
    inside_ = '<path d="M-8 78 C-60 40 -52 -40 0 -78 C58 -40 62 40 10 78Z" fill="#f0964c" transform="translate(10 0)"/>' + line("M30 -34 q14 10 8 20 q14 8 6 20 q10 10 0 20 q4 12 -10 18", 7, "#c9682c") if open_ else ""
    return at(x, y, r, line("M-4 74 L-30 104 M0 78 L-8 112 M4 78 L16 110 M8 74 L38 100", 3, "#c9a45c") + inside_ + shaded(n, "M0 82 C-46 52 -62 -20 -30 -62 C-16 -82 10 -84 24 -62 C46 -20 36 50 0 82Z", *BLU, line("M0 72 C-32 44 -44 -14 -18 -50 M2 70 C-18 40 -26 -8 -6 -38", 4, "#6f8ac0") + shine("M-36 -10 C-36 -34 -28 -50 -16 -60", 7, .4)), s)


ART = f"""{water("#8fc9d4", "#7fb9c4")}{ripples((36, 36), (330, 40))}{shaded("rock", "M-10 343 V250 C60 220 140 262 220 250 C300 238 380 226 458 256 V343Z", *fur("#6b7680"))}
{mussel("a", 78, 190, -26, .9)}{mussel("b", 378, 184, 24, .92)}{mussel("c", 158, 158, -12, 1.08)}{mussel("d", 306, 164, 14, 1.02, True)}{mussel("e", 232, 178, 2, 1.28, True)}{mussel("f", 124, 252, -34, .72)}{mussel("g", 352, 258, 34, .72)}{mussel("h", 286, 272, 14, .66)}<g fill="#f7f3ea" stroke="#c2bcae" stroke-width="2"><path d="M44 300 l8 -18 h10 l8 18Z"/><path d="M400 306 l7 -16 h9 l7 16Z"/><path d="M178 312 l6 -14 h8 l6 14Z"/></g>"""
save(__file__, ART)
