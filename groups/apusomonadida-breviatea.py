"""Apusomonads gliding on one trailing whip like snails without a shell, feeling ahead with a little snout."""
from _germ import *


def glide(x, y, s, c, r=0):
    a, b, w = germ(c)
    return at(x, y, r, whip(-70, 14, 176, 120, w, 6, 44, 5) + line("M-44 22 l-8 14 M-14 26 l-2 14 M18 26 l6 12", 5, b) + skin("M-76 16 C-74 -30 -30 -54 16 -48 C54 -42 76 -16 74 8 C72 24 40 26 0 26 C-40 26 -76 30 -76 16Z", c, 6, grains(-20, -8, 38, 20, 14, 3, w)) + skin("M58 -6 C74 -18 98 -16 102 -4 C104 8 84 16 62 14Z", c, 4) + whip(100, -8, -30, 50, w, 6, 28) + nucleus(28, -10, 15, "#5a4fa8"), s)


bacs = "".join(rod([(x, y, 6), (x + 16, y - 3, 6)], c) for x, y, c in ((372, 238, "#e0a83c"), (404, 246, "#e0a83c"), (386, 262, "#d9708c"), (24, 250, "#d9708c"), (330, 296, "#e0a83c"), (80, 308, "#d9708c"), (200, 312, "#e0a83c"), (418, 300, "#d9708c")))
ART = f"""{close("#e6e0ee", "#f3eff8")}<path d="M-10 238 C100 230 330 232 458 240 V343 H-10Z" fill="#c9b894"/><g fill="#b5a27c">{"".join(f'<ellipse cx="{(i * 83 + 30) % 448}" cy="{262 + (i * 37) % 66}" rx="{12 + i % 3 * 5}" ry="7"/>' for i in range(14))}</g>{bacs}{glide(206, 190, 1.24, "#5fa8a0")}{glide(116, 84, .66, "#e0905c", -14)}{glide(340, 96, .6, "#a87ad0", 12)}"""
save(__file__, ART)
