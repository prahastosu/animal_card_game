"""Rudists, clams that grew into cones and lids and out-built the corals in the age of dinosaurs."""
from _soft import *


def rudist(n, x, y, s, r=0, lift=0):
    return at(x, y, r, (f'<path d="M-56 -140 L56 -140 L54 -{156 + lift} L-54 -{156 + lift}Z" fill="#5f5747"/>' + line(" ".join(f"M{a} -150 v-{8 + lift}" for a in range(-34, 40, 11)), 4, "#d0c8b8") if lift else "")
              + shaded(n, "M-58 -146 C-50 -90 -40 -40 -22 10 H22 C40 -40 50 -90 58 -146 C30 -136 -30 -136 -58 -146Z", *STONE, line(" ".join(f"M{f * 54:.0f} -146 L{f * 20:.0f} 12" for f in (-.8, -.5, -.2, .1, .4, .7)), 5, "#766d59") + line("M-60 -112 q60 16 120 0 M-54 -76 q54 14 108 0 M-46 -40 q46 12 92 0", 3, "#c2b9a4"))
              + at(0, -lift, -lift * .3, shaded(n + "l", "M-60 -148 C-56 -172 -30 -182 0 -182 C30 -182 56 -172 60 -148 C30 -138 -30 -138 -60 -148Z", *HORN, line("M0 -180 V-142 M-22 -178 L-32 -143 M22 -178 L32 -143", 3.4, "#a39982"))), s)


ART = f"""{sea(22)}{bubbles(404, 64)}{ground(tufts=())}{rudist("b", 80, 296, .95, -8)}{rudist("c", 372, 296, 1, 8)}{rudist("d", 146, 304, .7, -3)}{rudist("e", 306, 306, .72, 4, 8)}{rudist("a", 226, 300, 1.32, 0, 12)}{fish("f", 60, 70, 8, .9)}{fish("f2", 104, 94, 6, .7)}"""
save(__file__, ART)
