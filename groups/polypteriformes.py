"""Bichir rising for a gulp of air: a row of little sails on its back, breathing with lungs."""
from _feather import swell
from _fish import *

OLIVE = fur("#8f8a4c")
P = [(66, 258, 10), (116, 246, 21), (180, 216, 29), (244, 176, 32), (298, 130, 28), (330, 98, 14)]
s_ = smooth(P)
flags = "".join(at(round(x + nx * r, 1), round(y + ny * r, 1), round(degrees(atan2(nx, -ny)), 1), f'<path d="M10 6 L-4 -26 L-24 -18 L-12 6Z" fill="#6b6630"/>' + line("M8 2 L-4 -26", 3, "#4a4720")) for x, y, r, nx, ny in s_[7:40:4])
ART = f"""{swell(76, "#a9d0c4")}{bed("#b89f6c", "#8a7448")}{weed(40, 170)}{weed(410, 190)}{weed(390, 120, "#8fb85c")}
{fan("t", 72, 256, 166, 54, 58, far(OLIVE), 5)}{flags}{fan("pf", 296, 164, 80, 44, 34, far(OLIVE), 5)}
{trunk("body", P, OLIVE, "#efe2b0", "".join(line(f"M{x + nx * r * .9:.0f} {y + ny * r * .9:.0f} L{x - ny * 8:.0f} {y + nx * 8:.0f} L{x + nx * r * .1:.0f} {y + ny * r * .1:.0f}", 5, "#5a5628") for x, y, r, nx, ny in s_[8:42:5]), low=.95, deep=.48)}
{fan("p", 268, 182, 96, 50, 42, OLIVE, 5)}{fan("v", 118, 262, 120, 30, 26, OLIVE, 3)}{line("M300 100 C306 118 304 136 296 152", 3, "#5a5628")}{look(314, 104, 6, "#e8c04c", "#3f3c1c")}{line("M340 98 C334 108 326 116 318 118 M334 86 l8 -8", 3, "#4a4720")}
{line("M300 74 q36 -14 72 0 M284 62 q52 -20 104 0", 3.4, "#ffffff")}{bubbles(376, 130, "#ffffff")}"""
save(__file__, ART)
