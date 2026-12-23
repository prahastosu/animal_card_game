"""Springbok at a full run: hind hoof pushing off the ground, forelegs reaching."""
from _mammal import *

FUR = fur("#cf8f4e")
WHITE = "#fdf6e8"
BROWN = "#6b3a1e"
HORNS = ("#6b5f58", "#3f3632", "#26201d")
BODY = [(108, 148, 28), (144, 140, 37), (200, 140, 39), (248, 134, 29)]
NECK = [(240, 134, 28), (274, 108, 18), (300, 84, 14)]
ART = f"""{ground(**SAVANNA)}<path d="M40 297 q-18 -14 -40 -3 v7 h48Z M98 298 q-12 -11 -28 0Z" fill="#dcc48c"/>
{hoof("hf", [(132, 158), (160, 196), (132, 226), (150, 262)], 17, far(FUR), rot=-14)}{hoof("af", [(246, 146), (296, 164), (340, 176), (380, 196)], 13, far(FUR), rot=-52)}
{trunk("body", BODY, FUR, WHITE, stripe(BODY, -.38, 11, BROWN) + f'<path d="M66 100 H108 C122 122 120 152 100 180 H66Z" fill="{WHITE}"/>', low=1.0, deep=.62)}{tailed("tail", [(88, 134, 5), (68, 138, 4), (52, 150, 3)], fur(WHITE, .5, .16))}
{shaded("neck", tube(*NECK), *FUR, f'<path d="M262 158 L308 92 L322 110 L282 168Z" fill="{WHITE}"/>')}
{hoof("h", [(116, 156), (106, 204), (70, 236), (46, 284)], 27, FUR, rot=26)}{hoof("a", [(232, 148), (276, 184), (316, 210), (350, 240)], 19, FUR, rot=-38)}
{at(312, 74, 8, curved("h2", [(6, -16, 5), (18, -36, 5), (14, -54, 3.500), (4, -62, 1)], far(HORNS), "#8a7d74") + shaded("head", "M-24 -8 C-20 -26 2 -26 14 -18 C30 -10 46 -2 54 6 C58 14 48 19 38 18 C22 21 2 22 -10 18 C-24 14 -30 2 -24 -8Z", *fur(WHITE, .5, .16), f'<path d="M-30 -30 H4 C-4 -14 -14 2 -30 10Z" fill="{FUR[1]}"/><path d="M4 -12 C18 -8 32 2 44 12 L36 14 C24 8 12 0 2 -4Z" fill="{BROWN}"/>') + ear("e", -17, -8, -48, 6, 24, FUR, WHITE, .7) + curved("h1", [(-2, -14, 6), (6, -36, 5.500), (2, -54, 4), (-8, -64, 1)], HORNS, "#8a7d74") + look(10, -8, 5.200, "#24160f", BROWN) + nose(52, 7, 4.200, "#2a1c16") + line("M46 15 C40 17 34 16 28 13", 1.900, "#a08a70"), 1.02)}"""
save(__file__, ART)
