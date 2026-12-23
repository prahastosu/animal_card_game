"""Oranges and a cut lemon, with the waxy blossom that perfumes whole valleys."""
from _plant import *


def slice_(x, y, r, rind, flesh, rot=0, n=10):
    seg = "".join(at(0, 0, i * 360 / n, f'<path d="M0 {-r * .1:.1f} L{-r * .2:.1f} {-r * .66:.1f} Q0 {-r * .86:.1f} {r * .2:.1f} {-r * .66:.1f}Z" fill="{flesh}" stroke="{flesh}" stroke-width="3" stroke-linejoin="round"/>' + line(f"M0 {-r * .34:.1f} V{-r * .6:.1f}", 2.4, mix(flesh, "#ffffff", .45))) for i in range(n))
    return at(x, y, rot, f'<circle r="{r}" fill="{rind}"/><circle r="{r * .9:.1f}" fill="#fff8e3"/>{seg}')


blo = lambda x, y, s, r=0: at(x, y, r, petals(0, 0, 5, 40, 12, "#ffffff", 0, "point", edge="#cfd6c0") + "".join(at(0, 0, a, line("M0 0 V-12", 3, "#fffbe6") + '<circle cy="-14" r="3" fill="#f0b42c"/>') for a in range(0, 360, 36)) + '<circle r="5" fill="#a8c95c"/>', s)
pores = spots([(x, y, 2) for x, y in ((-20, 20), (6, 30), (26, 10), (14, -14), (-6, 2), (-34, 0), (34, -20), (-14, 40))], "#d9701c")
ART = f"""{close("#cfe6e3", "#e4f2f0")}{stalk([(-10, 40), (120, 60), (240, 44), (360, 60), (460, 36)], 12, "#7a6a48")}{"".join(foliage(x, y, r, 110, 46, c, "oval", 5) for x, y, r, c in ((120, 58, 214, "#3f7a3c"), (180, 52, 160, "#4f8f42"), (290, 50, 200, "#3f7a3c"), (330, 56, 146, "#4f8f42"), (60, 50, 190, "#5f9c45"), (396, 52, 170, "#5f9c45"), (240, 46, 20, "#5f9c45")))}{line("M150 58 V100 M262 48 V90", 6, "#7a6a48")}{ball("o1", 150, 156, 60, fur("#f0862c"), inside=pores)}{ball("o2", 266, 140, 56, fur("#f0862c"), inside=pores)}{slice_(222, 250, 62, "#f0862c", "#f7a83c", 8)}{at(352, 236, 20, shaded("lemon", "M-74 0 C-62 -8 -56 -44 0 -44 C52 -44 56 -12 72 -4 C80 0 78 8 70 10 C54 18 46 44 0 44 C-52 44 -60 12 -74 8Z", *fur("#f7d93c"), spots([(-20, 14, 2), (10, 20, 2), (24, -8, 2), (-6, -10, 2), (-34, 2, 2)], "#d9b01c")))}{slice_(96, 278, 38, "#f7d93c", "#f7e37c", 0, 8)}{blo(350, 122, 1.1, 10)}{blo(400, 150, .8)}{blo(48, 170, .8)}"""
save(__file__, ART)
