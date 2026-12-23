"""Cotylorhynchus: a barrel-shaped plant eater with an absurdly small head."""
from _reptile import *

BODY = [(12, 288, 3), (50, 272, 13), (96, 238, 34), (160, 202, 66), (226, 196, 68), (282, 196, 46), (322, 180, 22), (342, 172, 16)]
HEAD = "M-14 -12 C-4 -22 14 -22 26 -14 C38 -10 42 -2 39 4 C34 11 22 13 10 14 C-6 15 -16 10 -18 2 C-18 -4 -18 -8 -14 -12Z"
ART = f"""{ground()}
{limb("hf", [(166, 236), (200, 256), (194, 286)], 24, STONE_FAR, 5, 10, 13, 16, INK, 10)}{limb("af", [(280, 220), (320, 240), (318, 284)], 23, STONE_FAR, 5, 10, 13, 16, INK, 10)}
{trunk("body", BODY, marks=line("M176 150 q-12 40 2 84 M206 142 q-12 46 2 92 M236 146 q-10 44 4 86", 4), low=1.05)}
{limb("h", [(126, 232), (164, 258), (142, 292)], 31, STONE, 5, 10, 15, 16, INK, 12)}{limb("a", [(262, 230), (302, 252), (280, 292)], 29, STONE, 5, 10, 15, 16, INK, 12)}
{at(346, 166, 6, shaded("head", HEAD, *STONE) + line("M38 4 C28 4 20 6 10 7", 2.2) + eye(15, -6, 4.2) + '<ellipse cx="33" cy="-5" rx="3" ry="2" fill="#2f2a1e"/>', 1.1)}"""
save(__file__, ART)
