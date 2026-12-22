"""Paleozoic reef: horn corals curled like ram's horns around a honeycomb coral."""
from _soft import *


def horn_(n, x, y, r, s):
    P = [(-46, 66, 4), (-34, 36, 16), (-10, 4, 28), (4, -40, 38), (4, -58, 40)]
    return at(x, y, r, crown(4, -62, 34, 9, 58, "#b7ad9b", 9, .7, 8) + shaded(n, tube(*P[:-1]) , *STONE, rings(P, 5, 1, "#766d59", 6, 36)) + '<ellipse cx="4" cy="-62" rx="39" ry="13" fill="#d9d2c3"/><ellipse cx="4" cy="-61" rx="22" ry="7" fill="#766d59"/>' + crown(4, -52, 32, 7, 40, "#d0c8b8", 9, .9, 6), s)


hexes = "".join(f'<path d="M{x - 14} {y - 8} L{x} {y - 16} L{x + 14} {y - 8} V{y + 8} L{x} {y + 16} L{x - 14} {y + 8}Z" fill="#70675a" stroke="#c2b9a4" stroke-width="5"/>' for j, y in enumerate(range(150, 320, 24)) for x in range(130 + j % 2 * 14, 330, 28))
ART = f"""{sea(22)}{bubbles(60, 70)}{shaded("honey", "M118 306 C110 220 160 156 226 156 C292 156 340 220 332 306Z", *STONE, hexes)}{ground(tufts=())}{horn_("a", 92, 226, -8, 1.15)}{horn_("b", 366, 236, 14, 1)}{horn_("c", 226, 262, 4, .62)}{fish("f", 300, 70, 184, .9)}"""
save(__file__, ART)
