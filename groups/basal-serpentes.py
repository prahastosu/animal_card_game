"""Najash: a snake that still had two small back legs."""
from _reptile import *

A = [(16, 276, 3), (52, 262, 9), (92, 264, 15), (132, 274, 19), (178, 272, 21), (218, 250, 21), (226, 212, 20)]
B = [(226, 214, 20), (204, 182, 20), (206, 146, 19), (240, 122, 17), (282, 120, 15), (312, 126, 14)]
HEAD = "M-16 -14 C2 -24 30 -22 50 -12 C64 -6 70 2 66 9 C50 16 20 20 -6 17 C-20 12 -24 -6 -16 -14Z"
ART = f"""{ground()}
{limb("hf", [(112, 270), (132, 286), (150, 288)], 8, STONE_FAR, 3, 10, 9, 22)}
{shaded("a", tube(*A), *STONE, rings(A, 7, 3, MARK, 2, None, 1.1, .1) + stripe(A, -.7, 7, CREAM))}
{limb("h", [(96, 262), (118, 282), (100, 298)], 11, STONE, 3, 14, 11, 24)}
{shaded("b", tube(*B), *STONE, rings(B, 7, 3, MARK, 1, None, 1.1, .1) + stripe(B, -.7, 7, CREAM))}
{at(312, 126, 6, forked(62, 8, 6) + shaded("head", HEAD, *STONE) + line("M64 9 C44 10 26 11 10 12", 2.4) + eye(28, -6, 5) + '<ellipse cx="60" cy="0" rx="2" ry="1.400" fill="#2f2a1e"/>', 1.1)}"""
save(__file__, ART)
