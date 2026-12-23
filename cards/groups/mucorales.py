"""Black bread mould: Rhizopus pins springing off a slice of toast on creeping runners."""
from _germ import *


def pin(x, y, h, r, k=0):
    return line(f"M{x} {y} C{x + k * .2:.0f} {y - h * .4:.0f} {x + k:.0f} {y - h * .6:.0f} {x + k} {y - h}", 6, "#e6e3dc") + f'<circle cx="{x + k}" cy="{y - h}" r="{r}" fill="#2f2c38"/><circle cx="{x + k - r * .1:.1f}" cy="{y - h - r * .1:.1f}" r="{r * .8:.1f}" fill="#4a4658"/>' + grains(x + k, y - h, r * .7, r * .7, int(r * .9), 2, "#8f8aa3") + shine(f"M{x + k - r * .5:.0f} {y - h} q0 {-r * .4:.0f} {r * .36:.0f} {-r * .5:.0f}", 3.4, .55)


knot = lambda x, y: line(f"M{x} {y} l-12 20 M{x} {y} v24 M{x} {y} l12 20", 4, "#efece3")
bread = '<path d="M20 343 V268 C-20 236 20 206 80 212 C160 196 300 196 370 212 C430 206 470 236 428 268 V343Z" fill="#a8683a"/><path d="M40 343 V262 C6 240 40 222 86 228 C160 212 300 212 364 228 C410 222 442 240 408 262 V343Z" fill="#f3d9a3"/><g fill="#dcb878">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .6:.0f}"/>' for x, y, r in ((90, 300, 10), (150, 318, 7), (200, 296, 9), (270, 316, 11), (330, 300, 8), (376, 318, 8), (70, 264, 7), (380, 266, 8), (240, 268, 6))) + "</g>"
ART = f"""{close("#d9e0e8", "#ecf0f4")}{bread}<ellipse cx="224" cy="238" rx="150" ry="20" fill="#c9d3c0"/>{line("M100 238 C130 190 180 190 212 236 C240 190 300 190 336 238", 6, "#efece3")}{knot(100, 238)}{knot(212, 236)}{knot(336, 238)}{pin(100, 238, 110, 23, -34)}{pin(100, 238, 150, 25, 8)}{pin(212, 236, 130, 24, -40)}{pin(212, 236, 176, 30, 6)}{pin(212, 236, 120, 22, 46)}{pin(336, 238, 156, 26, -14)}{pin(336, 238, 108, 23, 36)}"""
save(__file__, ART)
