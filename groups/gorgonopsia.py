"""Inostrancevia: long-legged predator with sabre teeth hanging outside the jaw."""
from _reptile import *

BODY = [(18, 238, 3), (54, 226, 9), (96, 206, 19), (146, 192, 33), (208, 186, 36), (258, 172, 32), (286, 148, 25), (304, 132, 23)]
SKULL = "M-22 -24 C-4 -36 24 -34 46 -28 C68 -24 90 -20 98 -10 C102 0 98 10 90 12 C70 12 40 12 14 16 C-10 20 -32 0 -22 -24Z"
JAW = "M-16 8 C10 14 50 14 82 12 C92 18 90 32 80 36 C68 38 58 30 40 30 C16 32 -8 30 -20 20Z"
ART = f"""{ground()}
{limb("hf", [(142, 208), (170, 232), (150, 258), (162, 286)], 24, STONE_FAR, 5, 10, 12, 14, INK, 9)}{limb("af", [(260, 194), (282, 230), (286, 284)], 20, STONE_FAR, 5, 10, 12, 14, INK, 9)}
{trunk("body", BODY, marks=stripe(BODY, .6, 14, MARK), low=1.0)}
{limb("h", [(114, 210), (146, 238), (118, 264), (130, 292)], 30, STONE, 5, 10, 14, 14, INK, 10)}{limb("a", [(236, 196), (256, 238), (246, 292)], 25, STONE, 5, 10, 14, 14, INK, 10)}
{at(312, 124, 8, shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + '<path d="M58 6 C58 26 60 40 56 52 C70 42 76 24 74 6Z" fill="#f6f3ea" stroke="#c9bfaa" stroke-width="1.200"/>' + teeth(94, 10, 78, 11, 3, 8) + shaded("head", SKULL, *STONE, '<path d="M-30 -40 H40 L100 -14 V-6 C60 -20 20 -24 -26 -14Z" fill="#776c57"/>') + eye(24, -14, 5.400) + '<ellipse cx="90" cy="-7" rx="3" ry="2.200" fill="#2f2a1e"/>', 1.04)}"""
save(__file__, ART)
