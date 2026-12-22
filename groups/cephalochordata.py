"""Amphioxus half buried in the sand, straining the water: a fish shape with no skull and no eyes."""
from _fish import *

GLASS = fur("#e8b8a4")
A = [(96, 316, 13), (112, 262, 16), (158, 202, 19), (232, 158, 20), (306, 136, 15), (344, 130, 8)]
B = [(330, 320, 8), (336, 282, 10), (362, 240, 12), (400, 212, 10), (424, 204, 5)]


def chevrons(points, start, stop, step, colour):
    s = smooth(points)
    return line(" ".join(f"M{x + nx * r - ny * -6:.1f} {y + ny * r + nx * -6:.1f} L{x - ny * 5:.1f} {y + nx * 5:.1f} L{x - nx * r - ny * -6:.1f} {y - ny * r + nx * -6:.1f}" for x, y, r, nx, ny in s[start:stop:step]), 2.6, colour)


def lancelet(n, p):
    x, y = p[-1][:2]
    return (edge(n + "d", p, 6, 46, 8, fur("#f3d6c6"), rays=0) + edge(n + "v", p, 6, 30, 6, fur("#f3d6c6"), side=-1, rays=0)
            + line("".join(f"M{x} {y + 4} q{a} {b} {c} {d} " for a, b, c, d in ((10, 2, 18, 10), (6, 6, 10, 18), (2, 8, 0, 20), (12, -4, 22, 0))), 3, "#c98a78")
            + shaded(n, tube(*p), *GLASS, chevrons(p, 8, 44, 3, "#c98a78") + stripe(p, .45, 3, "#a86a5c")))


ART = f"""{ripples((40, 60), (300, 50))}{lancelet("b", B)}{lancelet("a", A)}
<path d="M0 296 C90 282 200 292 270 288 C340 284 400 292 448 288 V333 H0Z" fill="#d0b67c"/><path d="M0 296 C90 282 200 292 270 288 C340 284 400 292 448 288 V298 C390 300 330 294 260 298 C180 302 90 294 0 308Z" fill="#ead9a8"/>
<path d="M66 294 C78 276 146 274 160 292Z M306 290 C314 276 356 276 366 289Z" fill="#ead9a8"/><g fill="#f7efe0">{"".join(f'<circle cx="{x}" cy="{y}" r="3"/>' for x, y in ((372, 112), (390, 132), (384, 90), (406, 104), (356, 92)))}</g>"""
save(__file__, ART)
