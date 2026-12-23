"""Baryonyx fishing: crocodile snout with a kinked tip, one huge thumb claw."""
from _card import STONE, ground, save, shaded
from _theropod import INK, arm, at, bands, body, claw, eye, leg, line, teeth

BODY = [(6, 172, 2), (60, 160, 9), (118, 148, 18), (172, 144, 28), (224, 148, 34), (270, 142, 28), (300, 116, 17), (314, 86, 13), (326, 68, 12)]
HEAD = "M-12 -12 C2 -24 20 -24 34 -17 C54 -10 74 -8 88 -9 C100 -12 110 -6 109 3 C108 10 100 12 92 7 C74 8 50 11 22 16 C-2 20 -16 8 -12 -12Z"
JAW = "M2 14 C26 16 60 11 90 9 C100 10 104 14 98 17 C72 20 40 26 10 27Z"
FISH = "M-34 0 C-18 -15 14 -15 30 0 L46 -12 C42 -4 42 4 46 12 L30 0 C14 15 -18 15 -34 0Z"

ART = f"""{ground()}
<path d="M250 298 C300 290 380 290 448 294 V333 H236Z" fill="#cfcbc3"/><path d="M290 306 q12 -7 24 0 t24 0 M352 318 q12 -7 24 0 t24 0" fill="none" stroke="#f4f2f0" stroke-width="3" stroke-linecap="round"/>
{leg("far", (212, 158), (240, 206), (218, 248), (244, 287), 23, far=True)}
{arm("arm2", (276, 166), (300, 186), (330, 178), 10, 3, reach=10, nail=11, far=True)}
{body("body", BODY, bands([(56, 152, 14, 7), (84, 146, 18, 8), (112, 134, 22, 8), (226, 116, 24, 9), (256, 118, 22, 8), (284, 110, 18, 7), (302, 88, 14, 6)]))}
{leg("near", (180, 150), (204, 206), (170, 246), (186, 287), 28)}
{at(326, 64, 14, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + at(84, 14, 72, shaded("fish", FISH, "#d9d4ca", "#c0b9ab", "#9a917f", line("M-20 -9 C-15 -3 -15 3 -20 9 M-6 0 H22", 2)) + '<circle cx="-26" cy="-2" r="2.200" fill="#2f2a1e"/>', .8) + teeth(90, 6, 36, 13, 12, 5) + shaded("head", HEAD, *STONE, line("M-8 -2 C14 -10 40 -8 66 -4", 5, "#776c57")) + line("M100 9 C94 6 90 6 84 7 C64 9 44 11 28 14") + eye(24, -10) + '<ellipse cx="70" cy="-4" rx="3" ry="1.600" fill="#2f2a1e"/>', .98)}
{claw(292, 217, -4, 40, 6, INK)}{arm("arm", (264, 168), (268, 206), (298, 222), 12, 2, rot=40, reach=11, nail=11)}"""
save(__file__, ART)
