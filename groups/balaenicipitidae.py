"""Shoebill standing dead still in the papyrus swamp, waiting for a lungfish."""
from _feather import *

SLATE = fur("#8697a6")
HORNY = ("#ecd9ae", "#d3b97f", "#a08850")
reed = lambda x, h, b: line(f"M{x} 330 C{x} {330 - h * .5:.0f} {x + b} {330 - h * .7:.0f} {x + b} {330 - h}", 4, "#5f8f3c") + "".join(line(f"M{x + b} {330 - h} l{26 * cos(radians(a)):.0f} {26 * sin(radians(a)):.0f}", 2.4, "#7fae4c") for a in range(-170, 0, 20))
ART = f"""{reed(34, 250, -8)}{reed(72, 180, 8)}{reed(414, 230, 8)}{reed(384, 150, -6)}{swell(284, "#b9d6c4")}
{shank("lf", (206, 212), (226, 250), (218, 312), 16, far(SLATE), "#4f5a64", 1.15)}
{feathers(122, 214, 118, 150, 6, 52, 18, ("#56656f", "#6b7b8a"))}
{shaded("body", tube((124, 210, 20), (158, 186, 45), (200, 150, 50), (230, 112, 35), (240, 86, 27)), *SLATE, line("M226 128 l-4 16 M242 122 l-2 16 M232 156 l-6 16 M216 176 l-8 14", 3, "#64757f"))}
{shank("l", (176, 220), (198, 254), (188, 314), 18, SLATE, "#5f6b75", 1.15)}
{folded("w", 210, 142, -44, 158, 82, fur("#7a8b9a"), fur("#4f5d69"), 5, 3)}
{at(246, 74, 8, line("M-30 -8 l-20 -6 M-30 0 l-20 4 M-28 -16 l-16 -14", 6, "#7a8b9a") + shaded("bl", "M10 18 C44 30 78 38 100 34 C96 50 74 58 50 54 C28 50 8 40 2 28Z", *far(HORNY)) + shaded("bu", "M12 -22 C44 -34 88 -20 108 14 C114 30 108 44 100 40 C98 32 92 30 84 32 C58 32 30 26 6 20Z", *HORNY, line("M24 -14 C54 -20 82 -8 98 16", 3, "#a89058") + spots([(40, 8, 3), (58, 2, 2.5), (66, 16, 3), (30, 0, 2.5), (82, 18, 2.5)], "#a89058")) + shaded("head", "M-32 6 C-34 -22 -8 -36 14 -28 C28 -22 32 0 24 18 C8 32 -26 30 -32 6Z", *SLATE) + look(8, -8, 7, "#f3e29a", "#4f5a64"))}
{swell(304, "#8fb8a0", 1)}{line("M60 322 h50 M310 320 h70 M168 316 q20 -7 40 0 M200 312 q20 -7 40 0", 3, "#d3e6da")}"""
save(__file__, ART)
