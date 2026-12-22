"""Pansies and violets, with landing strips drawn on for bees."""
from _plant import *


def pansy(x, y, s, up, low, r=0):
    P = lambda a, c, w, L: at(0, 0, a, f'<path d="M0 0 C{-w} {-L * .2:.0f} {-w * 1.1:.0f} {-L * .9:.0f} 0 {-L} C{w * 1.1:.0f} {-L * .9:.0f} {w} {-L * .2:.0f} 0 0Z" fill="{c}" stroke="{mix(c, "#2a0a3a", .35)}" stroke-width="2.500"/>')
    blot = lambda a, L: at(0, 0, a, f'<path d="M0 0 C-22 {-L * .3:.0f} -20 {-L * .8:.0f} 0 {-L} C20 {-L * .8:.0f} 22 {-L * .3:.0f} 0 0Z" fill="#3a1a5a"/>')
    return at(x, y, r, P(-32, up, 40, 78) + P(32, up, 40, 78) + P(-92, low, 36, 66) + P(92, low, 36, 66) + P(180, low, 46, 72) + blot(-92, 38) + blot(92, 38) + blot(180, 42) + line("M0 6 V34 M-6 6 L-12 30 M6 6 L12 30 M-8 0 L-30 -4 M8 0 L30 -4 M-8 4 L-28 8 M8 4 L28 8", 2.4, "#f7d03c") + '<path d="M-9 -2 C-8 -12 8 -12 9 -2 C6 8 -6 8 -9 -2Z" fill="#f7d03c"/>', s)


viol = lambda x, y, s, r: at(x, y, r, line("M0 -20 C10 -34 24 -20 20 20 C16 60 0 80 0 130", 5, "#7fae4c") + "".join(at(0, 0, a, '<path d="M0 0 C-15 -8 -14 -34 0 -38 C14 -34 15 -8 0 0Z" fill="#7a4fc0" stroke="#4f2a8f" stroke-width="2"/>') for a in (-28, 28, -100, 100, 180)) + '<circle r="5" fill="#fff3c0"/>', s)
ART = f"""{close("#e6e3f0", "#f3f1f9")}{line("M140 170 C150 240 170 290 200 340 M318 160 C310 230 280 290 250 340 M228 270 C228 300 226 320 226 340", 7, "#7fae4c")}{heart(74, 316, -40, .9, "#5f9c45")}{heart(376, 316, 40, .9, "#5f9c45")}{heart(180, 334, -16, .7, "#6fae4c")}{heart(288, 334, 16, .7, "#6fae4c")}{viol(54, 170, .92, -8)}{viol(404, 180, .88, 10)}{viol(228, 48, .8, 0)}{pansy(138, 140, 1.12, "#8a5fd0", "#f7d95c", -8)}{pansy(314, 132, 1.12, "#7a2f6a", "#e88ab8", 8)}{pansy(228, 240, .96, "#f7f3fb", "#c9b0f0")}"""
save(__file__, ART)
