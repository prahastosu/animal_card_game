"""Dimetrodon: a tall arched sail, a deep head with a notch in the jaw, and teeth of two sizes."""
from _reptile import *

BODY = [(4, 284, 3), (52, 268, 9), (100, 246, 16), (150, 226, 30), (208, 218, 34), (258, 212, 28), (286, 196, 23), (304, 184, 21)]
SKULL = "M-22 -26 C-4 -40 22 -40 44 -30 C66 -22 88 -14 94 -2 C96 6 92 11 86 12 C80 14 76 8 70 4 C62 4 58 10 50 10 C32 12 14 12 -4 14 C-22 10 -32 -10 -22 -26Z"
JAW = "M-20 6 C4 8 40 12 84 8 C90 12 88 20 80 23 C54 30 16 30 -8 26 C-22 22 -26 12 -20 6Z"
ART = f"""{ground()}
{sail(BODY, lambda t: 146 * (1 - abs(2 * t - 1) ** 2.4), 19, 66, ("#c2b9a4", "#a39982", "#857b67"), DARK, 3)}
{limb("hf", [(154, 236), (190, 252), (180, 286)], 18, STONE_FAR, 5, 14, 12, 16, INK, 9)}{limb("af", [(264, 222), (300, 240), (298, 284)], 18, STONE_FAR, 5, 14, 12, 16, INK, 9)}
{trunk("body", BODY)}
{limb("h", [(126, 238), (166, 260), (142, 291)], 23, STONE, 5, 14, 14, 16, INK, 10)}{limb("a", [(244, 230), (282, 250), (260, 291)], 22, STONE, 5, 14, 14, 16, INK, 10)}
{at(312, 174, 6, teeth(12, 9, 48, 8, 5, 8) + shaded("jaw", JAW, "#a39982", "#8c826c", "#665d4b") + shaded("head", SKULL, *STONE) + claw(56, 8, 94, 15, 3.4, "#f6f3ea") + claw(80, 11, 94, 14, 3.4, "#f6f3ea") + claw(88, 10, 90, 10, 3, "#f6f3ea") + eye(20, -20, 5.6) + '<ellipse cx="82" cy="-7" rx="3" ry="2" fill="#2f2a1e"/>', 1.06)}"""
save(__file__, ART)
