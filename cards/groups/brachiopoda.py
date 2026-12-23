"""Lampshells moored to a rock by a stalk, valves ajar around a coiled feathery feeding arm."""
from _soft import *

SH = fur("#d9935c")


def lamp(n, x, y, r, s):
    lower = "M-70 6 C-84 -4 -84 -18 -66 -20 C-40 -8 20 4 84 12 C70 50 10 62 -36 42 C-56 32 -66 18 -70 6Z"
    upper = "M-60 -14 C-50 -52 0 -76 44 -62 C72 -54 86 -36 90 -22 C40 -14 -20 -8 -60 -14Z"
    growth = line("M-44 -18 C-32 -44 0 -56 32 -48 C54 -42 66 -30 70 -20 M-28 -16 C-14 -32 6 -40 26 -34 C40 -30 48 -24 50 -18", 3.4, "#a8602c")
    growth2 = line("M-50 6 C-30 32 10 42 66 14 M-40 2 C-20 18 14 26 46 10", 3.4, "#a8602c")
    arm = frond([(-40, -8), (10, -14), (56, -14), (72, -2), (58, 8), (40, 2)], 17, "#fff3d9", 6, 2, .2)
    return at(x, y, r, line("M-70 0 C-92 6 -100 26 -96 52", 15, "#a8866c") + f'<path d="M-62 -14 L88 -22 L84 14 L-60 10Z" fill="#8a3f34"/>' + arm + shaded(n + "l", lower, *SH, growth2) + shaded(n + "u", upper, *SH, growth), s)


ART = f"""{water("#8fc4cf", "#7eb4c0")}{ripples((60, 36), (330, 40))}{shaded("rock", "M-10 343 V258 C50 226 110 236 160 252 C240 276 340 262 458 286 V343Z", *fur("#7f8790"))}{lamp("a", 220, 178, -10, 1.35)}{lamp("b", 90, 92, -28, .62)}{lamp("c", 384, 252, 6, .62)}{line("M30 126 C28 180 36 210 44 238", 10, "#a8866c")}{bubbles(400, 90, "#ffffff")}"""
save(__file__, ART)
