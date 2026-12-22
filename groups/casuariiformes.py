"""Southern cassowary: horn-like casque, blue neck, red wattles, dagger claw on each foot."""
from _feather import *

NECKS = fur("#2f7fc4")
BODY = [(92, 176, 30), (134, 156, 54), (190, 152, 56), (234, 154, 36)]
NECK = [(232, 156, 24), (264, 134, 14), (280, 96, 12), (290, 66, 12)]
hang = "".join(plume(x, y, a, 70, 9, INKS[1 + i % 2]) for i, (x, y, a) in enumerate([(96 + k * 13, 176 + (k % 3) * 6, 118 - k * 4) for k in range(11)]))
ART = f"""{ground(**FOREST)}{leaf(404, 300, -160, 1)}
{shank("lf", (196, 190), (224, 236), (218, 287), 22, far(INKS), "#6b7a70", 1.500)}
{hang}{puff(BODY, INKS, 9)}{line("M120 120 q-26 24 -30 58 M150 112 q-30 34 -30 76 M182 108 q-26 40 -20 84 M210 116 q-20 34 -12 72", 3, "#5c5a60")}
{shank("l", (160, 196), (186, 240), (172, 289), 27, INKS, "#8a9a8a", 1.500)}{claw(196, 291, 4, 20, 3.600, "#2f2a26")}
{shaded("neck", tube(*NECK), *NECKS, '<path d="M250 90 C262 100 262 124 252 140 L230 150 V90Z" fill="#d9472e"/>')}<path d="M288 92 C284 106 284 124 290 130 C296 124 296 106 294 92Z M296 90 C296 104 298 118 304 122 C308 114 304 100 300 90Z" fill="#d9372a"/>
{at(296, 58, 4, bill("b", 18, 2, 8, 34, 15, INKS) + shaded("casque", "M-16 -8 C-20 -36 -6 -52 8 -48 C20 -42 22 -24 22 -6Z", *fur("#a89878"), line("M0 -40 C-4 -28 -4 -18 -2 -10", 2.400, "#6b5e48")) + shaded("head", "M-20 -2 C-18 -16 4 -20 18 -10 C26 -4 26 8 16 13 C2 16 -16 14 -20 -2Z", *fur("#4a9fd0")) + look(6, -2, 5.500, "#d9742c", "#1b1a1f"))}"""
save(__file__, ART)
