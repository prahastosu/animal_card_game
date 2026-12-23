"""Cryptomonads: slipper-shaped algae with a throat lined by tiny coiled springs they fire to leap away."""
from _germ import *


def crypto(x, y, r, s, c):
    a, b, w = germ(c)
    return at(x, y, r, whip(-34, -84, -62, 110, w, 9, 42) + whip(-26, -86, -44, 90, w, 8, 38) + skin("M-52 -86 C-34 -72 -14 -84 10 -86 C52 -84 66 -36 58 16 C50 70 24 96 0 96 C-34 92 -56 40 -60 -10 C-62 -40 -60 -70 -52 -86Z", c, 6, f'<path d="M4 -66 C38 -62 48 -24 42 14 C36 52 20 74 2 76 C16 40 20 -20 4 -66Z" fill="{b}"/><path d="M-40 -64 C-22 -52 -14 -20 -18 14 C-32 2 -44 -30 -40 -64Z" fill="{mix(c, "#ffffff", .8)}" stroke="{w}" stroke-width="3"/>' + spots([(-39, -36, 4), (-34, -18, 4), (-26, 0, 4), (-25, -42, 4), (-18, -24, 4), (-15, -4, 4)], w)) + nucleus(-6, 46, 15, "#3f5fa8"), s)


ART = f"""{deep("#1f5f7a", "#cfeaf0")}<path d="M120 0 H330 L420 333 H30Z" fill="#fff" fill-opacity=".10"/>{crypto(216, 188, 14, 1.12, "#d9604c")}{crypto(94, 130, -20, .62, "#e0a03c")}{crypto(362, 124, 30, .64, "#5f9ce0")}{crypto(376, 262, -10, .5, "#d9604c")}{crypto(70, 278, 24, .46, "#5f9ce0")}"""
save(__file__, ART)
