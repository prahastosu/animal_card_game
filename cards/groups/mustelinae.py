"""Stoat mid-bound: long tube of a body arched high, white belly, black tail tip."""
from _mammal import *

FUR = fur("#b5713a")
WHITE = "#fdf6e8"
INKY = "#2b2018"
BODY = [(134, 216, 23), (150, 176, 27), (192, 140, 28), (244, 138, 26), (290, 160, 23), (318, 170, 17)]
TAIL = [(130, 224, 9), (90, 226, 10), (54, 206, 10), (24, 174, 7)]
ART = f"""{ground(**MEADOW)}
{tailed("tail", TAIL, FUR, '<path d="M0 150 H60 V222 L40 222Z" fill="#2b2018"/>')}
{paw("hf", [(150, 220), (186, 246), (212, 272)], 15, far(FUR), claws=INKY, rot=10)}{paw("af", [(288, 176), (328, 204), (362, 214)], 11, far(FUR), claws=INKY, rot=10)}
{trunk("body", BODY, FUR, WHITE, low=.95)}
{paw("h", [(138, 216), (166, 256), (184, 284)], 23, FUR, claws=INKY, rot=6)}{paw("a", [(272, 164), (308, 212), (342, 236)], 16, FUR, claws=INKY, rot=16)}
{at(342, 148, 4, ear("e2", 2, -24, 14, 9, 12, far(FUR), "#e8c3a0") + shaded("head", "M-28 -12 C-24 -30 -2 -34 14 -26 C30 -20 42 -10 48 0 C50 10 42 16 30 16 C12 22 -12 20 -22 10 C-30 4 -32 -6 -28 -12Z", *FUR, f'<path d="M-26 8 C-4 2 20 4 54 4 V30 H-26Z" fill="{WHITE}"/>') + ear("e", -13, -22, -18, 10, 14, FUR, "#f0d0b0") + look(17, -9, 5, "#140e0a", "#6b3f1e") + nose(46, -1, 4.600, INKY) + line("M43 8 C36 12 30 12 23 10", 2, "#7a4a24") + whiskers(34, 4, 24, "#6b4a30"), 1.12)}"""
save(__file__, ART)
