"""Aloe vera, one leaf cut to show its cool clear gel."""
from _plant import *


def al(x, y, r, L, w, c, bend=0):
    P = [(0, 0, w), (bend * .3, -L * .5, w * .8), (bend, -L, 2)]
    s = smooth(P)
    teeth = "".join(f'<path d="M{a + k * nx * q:.0f} {b + k * ny * q - 5:.0f} l{k * nx * 8:.0f} {k * ny * 8 - 2:.0f} L{a + k * nx * q:.0f} {b + k * ny * q + 5:.0f}Z" fill="#f7e6b8"/>' for a, b, q, nx, ny in s[2:-2:2] for k in (1, -1))
    return at(x, y, r, teeth + shaded(f"a{r}{L}", tube(*P), *fur(c), spots([(a + nx * q * .4 * (1 if i % 2 else -1), b, 3.4) for i, (a, b, q, nx, ny) in enumerate(s[2:-5:2])], mix(c, "#ffffff", .5))))


bloom = line("M236 200 V60", 8, "#a8925c") + "".join(at(236, 56 + i * 9, k * (30 + i * 9), '<path d="M-5 0 C-7 -14 -5 -26 0 -34 C5 -26 7 -14 5 0Z" fill="#f0862c"/><path d="M-5 -24 L0 -36 L5 -24Z" fill="#f7c93c"/>') for i in range(9) for k in (1, -1)) + '<path d="M226 60 L236 22 L246 60Z" fill="#e8a04c"/>'
cut_ = shaded("cut", tube((318, 296, 27), (380, 290, 21), (450, 262, 6)), *fur("#5f9c56"), spots([(350, 288, 3.4), (372, 298, 3.4), (394, 284, 3.4), (414, 282, 3)], "#a8d6a0")) + at(308, 298, 6, '<ellipse rx="19" ry="28" fill="#4f8f42"/><ellipse rx="14" ry="22" fill="#d9f3e0"/>' + shine("M-6 -10 q-3 8 0 16", 4, .9) + '<path d="M-6 16 C-16 28 -12 36 -6 36 C0 36 2 28 -6 16Z" fill="#c9f0dc"/>')
ART = f"""{close("#f7e2d0", "#fcf0e5")}{bloom}<ellipse cx="180" cy="314" rx="160" ry="14" fill="#e0c4a8"/>{al(196, 270, -58, 170, 21, "#5f9c56", -24)}{al(216, 270, 58, 150, 21, "#5f9c56", 24)}{al(200, 274, -34, 200, 24, "#6faa62", -20)}{al(218, 274, 34, 190, 24, "#6faa62", 20)}{al(204, 276, -12, 200, 25, "#7fb86c", -12)}{al(216, 278, 12, 170, 25, "#7fb86c", 10)}{shaded("pot", "M140 256 H278 L262 320 H156Z", *fur("#c9683c"), '<rect x="134" y="256" width="150" height="18" fill="#d9845c"/>')}{cut_}"""
save(__file__, ART)
