"""Wheat, barley and oats, the grasses that built the first towns."""
from _plant import *


def wheat(x, y, s, r, c, awn=0, n=8):
    g = "".join((line(f"M{k * 9} {-i * 17 - 12} L{k * (16 + awn * .24):.0f} {-i * 17 - 20 - awn}", 2.4, mix(c, "#fff6d0", .3)) if awn else "") + at(k * 6, -i * 17, k * 26, f'<path d="M0 0 C-11 -8 -10 -24 0 -32 C10 -24 11 -8 0 0Z" fill="{c}"/><path d="M0 0 C10 -8 10 -24 0 -32Z" fill="{mix(c, "#7a4a10", .3)}"/>') for i in range(n) for k in (1, -1))
    return at(x, y, r, line("M0 0 C2 70 -4 130 0 240", 6, mix(c, "#7a8a3c", .35)) + g + at(0, -n * 17, 0, f'<path d="M0 6 C-10 -4 -8 -18 0 -28 C8 -18 10 -4 0 6Z" fill="{c}"/>'), s)


oat = lambda x, y, s: at(x, y, 0, line("M0 -130 V240", 5, "#a8b04c") + "".join(line(f"M0 {yy} q{k * 20} -14 {k * w} 8", 3, "#a8b04c") + at(k * w, yy + 8, k * -8, '<path d="M0 0 C-11 8 -9 28 0 40 C9 28 11 8 0 0Z" fill="#d9c98a"/><path d="M0 0 C9 10 9 28 0 40Z" fill="#b8a05c"/>') for yy, w in ((-20, 50), (-56, 44), (-90, 34), (-118, 20)) for k in (1, -1)), s)
ART = f"""{outdoors("#cfe6f3", "#f0dc9c", "#e0bc5c", "#c99c3c")}{"".join(line(f"M{x} 300 V{250 - x % 3 * 6}", 5, "#f0d07c") for x in range(6, 448, 17))}{oat(72, 160, 1)}{wheat(390, 262, .95, 8, "#d9b04c", 60)}{wheat(316, 246, .86, 4, "#c9a03c", 60, 7)}{wheat(150, 200, .95, -6, "#e8b43c")}{wheat(222, 226, 1.12, 2, "#f0b83c")}{wheat(268, 270, .74, 6, "#d9a02c")}{ball("lady", 222, 268, 11, fur("#e0402c"), 9, 0, line("M0 -9 V9", 2, "#2a1a14") + spots([(-5, -2, 2), (5, 2, 2), (-4, 4, 1.6)], "#2a1a14"))}"""
save(__file__, ART)
