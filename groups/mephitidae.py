"""Striped skunk giving its last warning: back turned up, tail flagged high."""
from _mammal import *

BLACK = ("#5c5658", "#2c282b", "#19161a")
WHITE = "#fbf7ee"
BODY = [(130, 214, 38), (172, 206, 46), (226, 218, 41), (266, 230, 30), (290, 232, 22)]
TAIL = [(118, 206, 15), (92, 166, 30), (92, 112, 42), (126, 62, 38), (176, 44, 14)]
puffs = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .72:.0f}" fill="#d6df9a" fill-opacity="{o}"/>' for x, y, r, o in ((46, 238, 22, .8), (24, 214, 16, .6), (30, 262, 14, .6), (66, 226, 12, .7)))
ART = f"""{ground(**MEADOW)}{puffs}
{tailed("tail", TAIL, BLACK, stripe(TAIL, .55, 15, WHITE) + stripe(TAIL, -.5, 9, WHITE))}
{paw("hf", [(170, 228), (192, 256), (186, 287)], 18, far(BLACK), claws="#cbbd9f")}{paw("af", [(270, 240), (296, 264), (302, 288)], 14, far(BLACK), claws="#cbbd9f")}
{trunk("body", BODY, BLACK, None, stripe(BODY, .72, 15, WHITE))}
{paw("h", [(140, 224), (166, 262), (148, 291)], 28, BLACK, claws="#cbbd9f")}{paw("a", [(250, 236), (266, 266), (260, 291)], 20, BLACK, claws="#cbbd9f")}
{at(320, 224, 8, ear("e2", 0, -20, 8, 8, 11, far(BLACK), None) + shaded("head", "M-28 -14 C-18 -30 8 -30 24 -20 C40 -10 54 0 58 8 C58 18 46 20 36 20 C14 24 -10 24 -22 14 C-32 6 -34 -6 -28 -14Z", *BLACK, f'<path d="M-34 -20 C-10 -30 16 -22 44 -2 L36 4 C14 -8 -8 -12 -34 -6Z" fill="{WHITE}"/>') + ear("e", -14, -12, -30, 9, 12, BLACK, "#6b6264") + look(17, 1, 4.600, "#5a3418", "#6b6264") + nose(56, 8, 5.500, "#8a6064") + line("M50 17 C42 19 34 18 28 16", 2, "#8a8286") + whiskers(42, 12, 22, "#d9d2c6"), 1.1)}"""
save(__file__, ART)
