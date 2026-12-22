"""Male ostrich at full sprint: two-toed feet, bare thighs, white plumes at wing and tail."""
from _feather import *

SKIN = fur("#d8a48e")
BODY = [(110, 142, 28), (150, 132, 46), (204, 134, 50), (244, 142, 32)]
NECK = [(240, 146, 21), (274, 128, 12), (300, 82, 9), (318, 44, 9)]
leg = lambda n, j, w, t: shaded(n, tube(*bones([(*p, w * k) for p, k in zip(j, (1, .66, .3, .24))])), *t)
foot = lambda n, x, y, r, t: at(x, y, r, shaded(n, "M-8 -7 C6 -10 26 -6 36 2 C36 8 28 9 18 8 H-8 C-13 4 -13 -4 -8 -7Z", *t) + claw(32, 2, 10, 10, 3, "#4a3830"))
ART = f"""{ground(**SAVANNA)}<path d="M40 297 q-20 -16 -44 -4 v8 h54Z M120 297 q-14 -12 -30 0Z" fill="#dcc48c"/>
{leg("lf", [(200, 156), (258, 184), (296, 224), (346, 258)], 24, far(SKIN))}{foot("ff", 352, 262, 20, far(SKIN))}
{feathers(112, 138, 160, 236, 8, 64, 17, ("#f7f4ee", "#ddd6ca"))}
{puff(BODY, INKS, 7)}
{leg("l", [(174, 158), (184, 208), (108, 222), (52, 268)], 31, SKIN)}{foot("f", 48, 272, 118, SKIN)}
{feathers(214, 128, 152, 186, 6, 92, 20, ("#f7f4ee", "#ddd6ca"))}{shaded("w", "M236 112 C206 98 160 106 142 128 C150 152 196 164 232 150 C246 140 246 122 236 112Z", *INKS, line("M212 118 q-12 8 -2 22 M190 118 q-12 8 -2 22", 3, "#5c5a60"))}
{shaded("neck", tube(*NECK), *SKIN)}
{at(324, 40, 6, bill("b", 14, 0, 4, 32, 15, fur("#d9a878"), gape=9) + shaded("head", "M-20 -6 C-18 -22 4 -24 16 -14 C24 -8 24 6 14 12 C2 16 -16 14 -20 -6Z", *SKIN) + look(4, -5, 7, "#4a2c18", "#6b4a3c") + line("M-2 -17 l-6 -9 M4 -18 l-2 -10 M10 -17 l3 -9", 2, "#5c4a42"))}"""
save(__file__, ART)
