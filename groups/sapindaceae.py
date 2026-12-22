"""Maple in autumn fire, its winged seeds helicoptering down."""
from _plant import *

HALF = [(0, -132), (14, -100), (34, -110), (28, -66), (52, -88), (58, -72), (92, -76), (80, -54), (96, -42), (54, -14), (60, 2), (6, 0), (0, 0)]


def maple(x, y, r, s, c):
    p = lambda k: " L".join(f"{k * a} {b}" for a, b in HALF)
    return at(x, y, r, line("M0 0 C2 24 -4 40 2 60", 5, mix(c, "#5f0a0a", .3)) + f'<path d="M{p(-1)}Z" fill="{c}" stroke="{c}" stroke-width="5" stroke-linejoin="round"/><path d="M{p(1)}Z" fill="{mix(c, "#5f0a0a", .2)}" stroke="{mix(c, "#5f0a0a", .2)}" stroke-width="5" stroke-linejoin="round"/>' + line("M0 0 V-112 M0 0 L-72 -60 M0 0 L72 -60 M0 0 L-46 -8 M0 0 L46 -8 M0 -46 L-18 -76 M0 -46 L18 -76 M-36 -30 L-66 -38 M36 -30 L66 -38", 3.6, mix(c, "#ffe0a0", .5)), s)


key = lambda x, y, r, s: at(x, y, r, "".join(f'<path d="M0 0 C{k * 20} -14 {k * 56} -14 {k * 72} 12 C{k * 70} 30 {k * 44} 24 {k * 10} 12Z" fill="#d9b07c"/>' + line(f"M{k * 14} 2 L{k * 60} 12 M{k * 14} 6 L{k * 50} 18", 2.4, "#a87a48") + f'<ellipse cx="{k * 8}" cy="6" rx="10" ry="8" fill="#96643c"/>' for k in (1, -1)) + line("M0 0 V-16", 3, "#96643c"), s)
ART = f"""{close("#cfe3ef", "#e6f1f7")}{maple(96, 120, -28, .72, "#f0a02c")}{maple(364, 126, 26, .78, "#f7b83c")}{maple(226, 222, 0, 1.36, "#e0402c")}{maple(76, 276, 40, .6, "#c9302c")}{key(340, 232, 14, .92)}{key(394, 296, -26, .76)}{key(180, 306, 160, .6)}{line("M300 204 q-12 10 -10 26 M376 196 q14 4 20 16 M366 268 q-10 6 -12 18", 4, "#ffffff")}"""
save(__file__, ART)
