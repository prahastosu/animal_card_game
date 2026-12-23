"""Axolotl, the salamander that never grows up: feathery gills, tadpole tail, small smile."""
from _fish import *

PINKY = fur("#f7b8c0", .4, .16)
GILL = "#e0507a"
P = [(30, 156, 4), (80, 186, 16), (146, 206, 28), (212, 204, 34), (268, 192, 31), (304, 184, 28)]
plumeg = lambda x, y, r, s: at(x, y, r, line("M0 0 C14 -6 34 -8 52 -4", 8, "#f0899c") + line(" ".join(f"M{a} {-3 - a * .08:.0f} l-5 -10 M{a} {-3 - a * .08:.0f} l-3 9" for a in range(12, 52, 7)), 4, GILL), s)
ART = f"""{ripples((40, 50), (320, 40))}{bed("#c9b48a", "#9f8658")}{weed(24, 120)}{weed(424, 150)}{weed(404, 90, "#8fb85c")}
<g transform="translate(0 16)">{edge("d", P, 0, 34, lambda t: 26 * (1 - t) + 4, fur("#f9d0d4", .4, .12), rays=0)}{edge("v", P, 0, 16, 18, fur("#f9d0d4", .4, .12), side=-1, rays=0)}
{limb("af", [(284, 212), (318, 236), (326, 264)], 15, far(PINKY), 4, 20, 13, 24, None)}{limb("lf", [(166, 226), (198, 244), (194, 270)], 15, far(PINKY), 5, 20, 12, 20, None)}
{trunk("body", P, PINKY, "#fde6e6", line(" ".join(f"M{x} 226 q-6 -14 0 -28" for x in range(170, 262, 18)), 2.6, "#e89aa6"), low=.98, deep=.45)}
{limb("l", [(140, 224), (118, 250), (138, 280)], 18, PINKY, 5, 16, 14, 20, None)}{limb("a", [(256, 214), (244, 246), (262, 278)], 18, PINKY, 4, 16, 14, 24, None)}
{shaded("head", "M284 158 C304 132 350 132 376 152 C398 168 400 192 384 206 C356 224 308 224 288 208 C274 192 272 174 284 158Z", *PINKY)}{plumeg(320, 142, 276, 1.2)}{plumeg(300, 152, 234, 1.3)}{plumeg(290, 172, 192, 1.25)}{line("M394 186 C376 204 344 208 320 198", 3.6, "#c9607a")}<circle cx="346" cy="168" r="6.500" fill="#2f1a22"/><circle cx="348" cy="166" r="2.200" fill="#fff"/><circle cx="386" cy="170" r="2.200" fill="#c9607a"/><ellipse cx="330" cy="186" rx="9" ry="5" fill="#f08a9c" fill-opacity=".6"/></g>"""
save(__file__, ART)
