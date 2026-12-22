"""Purse sponges hanging in a rock pool: little chalk vases, each with a crown of needles."""
from _soft import *

CREAM_ = ("#fffdf3", "#ede0c0", "#b8a67c")


def vase(n, x, y, r, s):
    return at(x, y, r, line(" ".join(f"M{f * 15:.0f} -88 L{f * 30:.0f} {-124 + abs(f) * 8:.0f}" for f in (-1, -.66, -.33, 0, .33, .66, 1)), 3, "#ffffff")
              + line(" ".join(f"M{a} {b} l{c} -7" for y_ in range(-70, 0, 12) for a, b, c in ((-30 * sin(pi * (y_ + 92) / 104) - 6, y_, -10), (30 * sin(pi * (y_ + 92) / 104) + 6, y_, 10))), 2.6, "#cdbd94")
              + shaded(n, "M-8 10 C-44 -8 -46 -56 -17 -90 H17 C46 -56 44 -8 8 10Z", *CREAM_, spots([(a + (i % 2) * 9, b, 3) for i, b in enumerate(range(-74, 2, 12)) for a in (-30, -12, 6, 24)], "#b8a67c")) + '<ellipse cy="-90" rx="17" ry="6" fill="#8a7a54"/>', s)


ART = f"""{water("#a4d6cf", "#8fc6bf")}{ripples((60, 40), (320, 36))}{line("M60 320 C50 250 80 210 56 130 M390 320 C404 250 376 200 396 120", 13, "#a8483c")}{line("M62 230 l-30 -34 M64 200 l28 -30 M392 230 l28 -32 M388 190 l-24 -30", 10, "#a8483c")}{shaded("rock", "M-10 343 V280 C60 256 120 250 200 262 C300 250 380 262 458 278 V343Z", *fur("#7f8a8f"))}
{vase("b", 134, 262, -14, 1.05)}{vase("c", 318, 262, 12, 1.15)}{vase("a", 224, 266, 0, 1.75)}{vase("d", 82, 276, -8, .6)}{vase("e", 376, 278, 10, .65)}{bubbles(110, 90, "#ffffff")}"""
save(__file__, ART)
