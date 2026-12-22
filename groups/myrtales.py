"""Eucalyptus: a flowering gum shedding its little caps to free a shock of red stamens."""
from _plant import *


def gum(x, y, s, r=0):
    rays = "".join(line(f"M0 0 Q{44 * sin(radians(a)):.0f} {-40 * cos(radians(a)):.0f} {70 * sin(radians(a)):.0f} {-66 * cos(radians(a)):.0f}", 3.6, c) + f'<circle cx="{71 * sin(radians(a)):.0f}" cy="{-67 * cos(radians(a)):.0f}" r="4" fill="#f7e07c"/>' for i, a in enumerate(range(-100, 101, 8)) for c in (("#e0304c", "#f0506a")[i % 2],))
    return at(x, y, r, rays + '<path d="M-26 -6 C-24 22 -10 32 0 40 C10 32 24 22 26 -6 C12 4 -12 4 -26 -6Z" fill="#8fae7c"/><path d="M4 38 C12 30 24 22 26 -6 L14 0 C14 18 10 28 4 38Z" fill="#6f8f64"/>', s)


bud = lambda x, y, r, s: at(x, y, r, '<path d="M-20 0 C-20 22 -8 30 0 36 C8 30 20 22 20 0Z" fill="#8fae7c"/><path d="M-22 0 C-20 -18 -6 -22 0 -36 C6 -22 20 -18 22 0Z" fill="#e0a07c"/>', s)
nut = lambda x, y, r, s: at(x, y, r, '<path d="M-22 -14 C-28 14 -14 28 0 34 C14 28 28 14 22 -14Z" fill="#8a6a4c"/><ellipse cy="-14" rx="22" ry="8" fill="#4f3826"/>', s)
lf = lambda x, y, r, L, c, b: foliage(x, y, r, L, 30, c, "lance", 0, bend=b)
ART = f"""{close("#e6dfd0", "#f3eee3")}{lf(110, 64, 160, 190, "#7fa88f", 30)}{lf(140, 60, 196, 180, "#6f9c84", -26)}{lf(300, 62, 164, 200, "#6f9c84", 26)}{lf(350, 66, 200, 180, "#7fa88f", -30)}{lf(400, 60, 160, 160, "#8fb8a0", 20)}{lf(50, 60, 190, 170, "#8fb8a0", -20)}{line("M-10 60 C120 40 300 80 460 40", 12, "#c98a6c")}{line("M222 60 C224 90 226 100 224 124 M224 110 C200 130 176 140 160 176 M224 110 C250 126 280 136 296 170 M224 124 V196", 7, "#a8ae7c")}{gum(160, 212, .98, -14)}{gum(300, 206, .98, 16)}{gum(226, 236, 1.14)}{bud(224, 142, 0, .8)}{nut(384, 292, 24, .9)}{nut(64, 290, -20, .8)}{at(330, 292, 150, '<path d="M-20 0 C-18 -16 -6 -20 0 -32 C6 -20 18 -16 20 0Z" fill="#e0a07c"/>')}"""
save(__file__, ART)
