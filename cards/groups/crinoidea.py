"""Sea lily holding its feathered parasol into the current, a red feather star walking off below."""
from _soft import *

stem = [(236, 306, 7), (226, 260, 7), (238, 210, 7), (224, 166, 7)]
fan_ = lambda n, colour, r, b, a0, a1: "".join(frond([(0, 0), (r * .34 * sin(t), -r * .42 * cos(t)), (r * .72 * sin(t * 1.1), -r * .72 * cos(t)), (r * sin(t * 1.25), -r * .82 * cos(t * 1.15))], b, colour[i % 2], 5, 3, .6, blunt=.45) for i in range(n) for t in (radians(a0 + (a1 - a0) * i / (n - 1)),))
star = lambda x, y, s: at(x, y, 0, "".join(at(0, 0, 0, frond([(0, 0), (k * 24, -30), (k * w, -40 + d), (k * (w + 14), -12 + d)], 14, c, 5, 3, .5, blunt=.5)) for k in (1, -1) for w, d, c in ((44, -36, "#d9382c"), (62, 0, "#b8281f"), (54, 34, "#d9382c"))) + '<ellipse rx="13" ry="10" fill="#8a1c18"/>' + line("M-6 8 l-8 12 M0 10 v13 M6 8 l8 12", 4, "#8a1c18"), s)
ART = f"""{deep("#1f4a66", "#6fa3bd")}{bed("#8f9cab", "#6f7c8c")}{shaded("stem", tube(*stem), *fur("#f0c96c"), rings(stem, 2, 1, "#a8842c"))}{line("M234 294 q-18 4 -30 18 M238 298 q14 4 28 16 M236 300 l-4 18 M224 258 q-12 2 -18 12 M232 256 q10 4 14 14 M234 214 q-12 0 -18 10 M242 210 q10 4 12 14", 4, "#d9ac4c")}
{at(222, 156, -4, fan_(11, ("#f7c94c", "#e8a83c"), 128, 22, -92, 92) + shaded("cup", "M-20 -20 C-16 8 -8 16 0 18 C8 16 16 8 20 -20 C8 -28 -8 -28 -20 -20Z", *fur("#f0b84c")))}{star(76, 276, .82)}{star(384, 284, .7)}"""
save(__file__, ART)
