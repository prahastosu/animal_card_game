"""Smilodon stalking: belly to the ground, shoulders high, bobbed tail, sabres as long as a hand."""
from _mammal import *

BODY = [(96, 218, 32), (140, 214, 42), (196, 220, 42), (252, 200, 50), (300, 206, 38)]
HEAD = "M-42 -14 C-38 -44 0 -52 26 -40 C44 -32 58 -20 66 -8 C70 6 62 18 48 20 C20 26 -16 34 -34 20 C-44 10 -46 -4 -42 -14Z"
ART = f"""{ground(tufts=((14, 74, -9), (30, 96, 6), (48, 66, 12), (400, 40, -8), (414, 56, 5), (428, 36, 8)))}
{tailed("tail", [(74, 206, 12), (52, 212, 9), (40, 228, 7)])}
{paw("hf", [(142, 232), (192, 252), (166, 270), (184, 288)], 22, STONE_FAR, claws=INK)}{paw("af", [(292, 218), (342, 246), (374, 285)], 22, STONE_FAR, claws=INK, size=1.150)}
{trunk("body", BODY, marks=dots(BODY, 6, 5.500, MARK, .55, 3) + dots(BODY, 6, 5, MARK, .05, 6), low=1.02)}
{paw("h", [(116, 224), (172, 242), (110, 266), (134, 290)], 36, STONE, claws=INK)}{paw("a", [(262, 208), (240, 250), (270, 288)], 34, STONE, claws=INK, size=1.100)}
{at(340, 192, 4, ear("e2", 4, -38, 10, 12, 18) + shaded("jaw", "M-12 14 C10 20 34 20 50 28 C58 36 54 50 46 50 C26 48 2 42 -18 28Z", *STONE_FAR) + '<path d="M6 14 L58 12 L48 32 C32 26 18 22 6 14Z" fill="#4a4030"/>' + shaded("head", HEAD, *STONE, f'<path d="M22 6 C38 -6 58 -4 74 4 V34 H12Z" fill="{CREAM}"/>') + '<path d="M39 12 L53 10 C58 32 52 52 41 68 C36 48 36 30 39 12Z" fill="#f6f3ea"/><path d="M53 10 C58 32 52 52 41 68 C48 48 50 30 48 11Z" fill="#d8cfba"/>' + ear("e", -18, -34, -18, 14, 20) + eye(25, -17, 5.800) + nose(63, -8, 8) + spots([(44, 2, 1.500), (50, 5, 1.500), (42, 8, 1.500)], DARK), 1.0)}"""
save(__file__, ART)
