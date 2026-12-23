"""Penicillium: the blue-green mould on an old orange, its spore brushes, and the drug that came from it."""
from _germ import *

chain = lambda x, y, a, n: "".join(f'<circle cx="{x + i * 13 * sin(radians(a)):.1f}" cy="{y - i * 13 * cos(radians(a)):.1f}" r="{7.4 - i * .3:.1f}" fill="#5fb0a0" stroke="#2f6f68" stroke-width="2.500"/>' for i in reversed(range(n)))
brush = lambda x, y, s: at(x, y, 0, line("M0 120 V0 M0 30 L-24 -8 M0 30 L24 -8", 9, "#cfe0d0") + "".join(line(f"M{bx} {by} L{bx + 20 * sin(radians(a)):.0f} {by - 20 * cos(radians(a)):.0f}", 6, "#a8c9b0") + chain(bx + 25 * sin(radians(a)), by - 25 * cos(radians(a)), a, 6) for bx, by, aa in ((-24, -8, (-38, -20)), (0, 0, (-7, 7)), (24, -8, (20, 38))) for a in aa), s)
orange = ball("or", 128, 214, 90, fur("#f0923c"), 86, 0, spots([(-40, 40, 3), (0, 56, 3), (40, 44, 3), (-60, 10, 3), (56, 14, 3), (20, 66, 3), (-20, 70, 3)], "#d9701c") + f'<path d="{lobes(14, -34, 62, 7, .06, .8)}" fill="#ffffff"/><path d="{lobes(14, -34, 50, 6, .06, .8)}" fill="#8fc4b0"/><path d="{lobes(14, -34, 34, 5, .07, .8)}" fill="#4f9484"/>' + grains(14, -34, 40, 32, 30, 2.6, "#2f6f68"))
pill = lambda x, y, r: at(x, y, r, '<rect x="-30" y="-13" width="60" height="26" rx="13" fill="#e0504c"/><path d="M0 -13 H17 A13 13 0 0 1 17 13 H0Z" fill="#fff6ec"/>' + line("M-18 -6 H14", 3, "#ffffff"))
ART = f"""{close("#e6e3d3", "#f3f1e6")}<ellipse cx="224" cy="302" rx="210" ry="16" fill="#cfcab0"/>{orange}{at(0, 0, 0, brush(316, 170, 1.24))}{brush(410, 210, .74)}{line("M250 318 C290 300 340 320 420 304", 9, "#cfe0d0")}{pill(250, 290, -16)}{pill(376, 300, 14)}"""
save(__file__, ART)
