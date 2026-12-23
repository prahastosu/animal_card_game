"""Archaeocyathids, the first animals to build reefs: cups inside cups, the front one cut open."""
from _soft import *


def cup(n, x, y, s, cut=False):
    holes = spots([(a + (i % 2) * 12, b, 4) for i, b in enumerate(range(-126, -6, 16)) for a in (-52, -28, -4, 20, 44)], "#766d59")
    front = (shaded(n + "in", "M-40 -146 H40 L16 -26 L0 -10 L-16 -26Z", "#857b67", "#70675a", "#554d40", line(" ".join(f"M{a} -150 L{a * .3:.0f} -10" for a in (-24, 0, 24)), 3, "#554d40"))
             + line(" ".join(f"M{f * (42 - (146 + b) * .22):.0f} {b} L{f * (62 - (146 + b) * .34):.0f} {b + 4}" for f in (1, -1) for b in range(-130, -30, 16)), 5, "#554d40")) if cut else ""
    return at(x, y, 0, shaded(n, "M-66 -146 C-56 -90 -36 -40 -16 0 L-26 16 H26 L16 0 C36 -40 56 -90 66 -146Z", *STONE, "" if cut else holes) + front
              + '<ellipse cy="-146" rx="66" ry="19" fill="#d9d2c3"/><ellipse cy="-146" rx="42" ry="11" fill="#857b67"/><ellipse cy="-145" rx="30" ry="7" fill="#4a4030"/>' + line(" ".join(f"M{43 * cos(radians(a)):.0f} {-146 + 11 * sin(radians(a)):.0f} L{64 * cos(radians(a)):.0f} {-146 + 18 * sin(radians(a)):.0f}" for a in range(0, 360, 24)), 3, "#8c826c"), s)


ART = f"""{sea(22)}{bubbles(396, 70)}{ground(tufts=())}{cup("b", 92, 282, .95)}{cup("c", 366, 282, 1.05)}{cup("d", 302, 290, .6)}{cup("a", 218, 292, 1.35, True)}{cup("e", 142, 302, .5)}"""
save(__file__, ART)
