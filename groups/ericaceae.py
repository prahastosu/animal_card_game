"""Blueberries, dusty blue with a little crown, beside the bell flowers they came from."""
from _plant import *


def berry(n, x, y, r, c="#4a5fb0"):
    return ball(n, x, y, r, fur(c)) + at(x + r * .18, y + r * .3, 0, "".join(at(0, 0, a, f'<path d="M{-r * .16:.1f} {-r * .2:.1f} L0 {-r * .5:.1f} L{r * .16:.1f} {-r * .2:.1f}Z" fill="#2c3870"/>') for a in range(0, 360, 72)) + f'<circle r="{r * .25:.1f}" fill="#1f2850"/>')


bell = lambda x, y, r: at(x, y, r, line("M0 -30 V-18", 4, "#c98a6c") + '<path d="M-10 -20 C-24 -8 -22 18 -13 26 L-16 33 L-6 29 L0 35 L6 29 L16 33 L13 26 C22 18 24 -8 10 -20Z" fill="#fdf0f3"/><path d="M4 -20 H10 C24 -8 22 18 13 26 L16 33 L6 29 C14 14 14 -8 4 -20Z" fill="#f0c9d3"/>')
TW = [(-10, 50), (110, 76), (220, 64), (330, 84), (460, 56)]
ART = f"""{close("#dcd9ea", "#eeecf5")}{sprig(TW, lambda x, y, r, t: foliage(x, y, r, 92, 42, "#5f9c56" if t * 20 % 2 < 1 else "#4f8f4c", "oval", 4), 6, 3, lean=58)}{stalk(TW, 11, "#96603f")}{line("M200 66 C200 100 190 120 170 150 M200 80 C210 120 230 130 250 150 M200 90 V180", 5, "#96603f")}{berry("b1", 140, 152, 37)}{berry("b2", 214, 140, 39, "#5a70c0")}{berry("b3", 282, 164, 36)}{berry("b4", 172, 214, 40, "#5a70c0")}{berry("b5", 248, 222, 41)}{berry("b6", 210, 284, 34, "#c97a9c")}{berry("b7", 318, 226, 27, "#a8c07c")}{line("M352 80 C360 110 380 120 396 130 M352 84 C352 110 350 120 350 134 M60 66 C56 90 50 100 46 116 M60 66 C74 90 84 100 88 116", 4, "#96603f")}{bell(352, 162, 4)}{bell(396, 156, -10)}{bell(46, 146, 8)}{bell(90, 146, -8)}"""
save(__file__, ART)
