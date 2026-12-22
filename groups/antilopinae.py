"""Springbok pronking: legs stiff, back arched, white fan on the rump open."""
from _mammal import *

FUR = fur("#cf8f4e")
WHITE = "#fdf6e8"
BROWN = "#6b3a1e"
HORNS = ("#6b5f58", "#3f3632", "#26201d")
BODY = [(134, 158, 28), (166, 134, 36), (212, 126, 38), (250, 138, 27)]
NECK = [(242, 138, 28), (274, 112, 18), (298, 86, 14)]
ART = f"""{ground(**SAVANNA)}<ellipse cx="206" cy="300" rx="96" ry="6" fill="#8a6238" fill-opacity=".45"/>
{hoof("hf", [(160, 160), (172, 198), (168, 228), (176, 258)], 16, far(FUR), rot=14)}{hoof("af", [(250, 150), (262, 190), (268, 222), (276, 254)], 13, far(FUR), rot=14)}
{trunk("body", BODY, FUR, WHITE, stripe(BODY, -.38, 11, BROWN), low=1.0, deep=.62)}
<path d="M112 172 C100 146 116 116 146 104 C172 94 196 88 214 86 C200 98 176 108 160 122 C146 136 138 160 134 182Z" fill="{WHITE}"/><path d="M116 168 C108 148 120 124 146 112" fill="none" stroke="#e3d6bf" stroke-width="3" stroke-linecap="round"/>{tailed("tail", [(118, 160, 5), (104, 176, 4), (98, 196, 3)], fur(WHITE, .5, .16))}
{shaded("neck", tube(*NECK), *FUR, f'<path d="M262 160 L306 92 L320 110 L282 170Z" fill="{WHITE}"/>')}
{hoof("h", [(142, 162), (150, 204), (142, 236), (148, 270)], 25, FUR, rot=14)}{hoof("a", [(234, 148), (240, 194), (243, 230), (249, 265)], 18, FUR, rot=12)}
{at(312, 74, 8, curved("h2", [(6, -16, 5), (18, -36, 5), (14, -54, 3.500), (4, -62, 1)], far(HORNS), "#8a7d74") + shaded("head", "M-24 -8 C-20 -26 2 -26 14 -18 C30 -10 46 -2 54 6 C58 14 48 19 38 18 C22 21 2 22 -10 18 C-24 14 -30 2 -24 -8Z", *fur(WHITE, .5, .16), f'<path d="M-30 -30 H4 C-4 -14 -14 2 -30 10Z" fill="{FUR[1]}"/><path d="M4 -12 C18 -8 32 2 44 12 L36 14 C24 8 12 0 2 -4Z" fill="{BROWN}"/>') + ear("e", -17, -8, -48, 6, 24, FUR, WHITE, .7) + curved("h1", [(-2, -14, 6), (6, -36, 5.500), (2, -54, 4), (-8, -64, 1)], HORNS, "#8a7d74") + look(10, -8, 5.200, "#24160f", BROWN) + nose(52, 7, 4.200, "#2a1c16") + line("M46 15 C40 17 34 16 28 13", 1.900, "#a08a70"), 1.02)}"""
save(__file__, ART)
