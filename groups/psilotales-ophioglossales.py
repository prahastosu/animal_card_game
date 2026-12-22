"""Whisk fern, all forks and yellow beads and no real leaves; beside it an adder's-tongue."""
from _plant import *


def whisk(x, y, a, length, w, depth):
    x2, y2 = x + length * cos(radians(a)), y + length * sin(radians(a))
    here = line(f"M{x:.0f} {y:.0f} L{x2:.0f} {y2:.0f}", round(w, 1), "#6fae45" if depth % 2 else "#5f9c3c")
    beads = "".join(f'<circle cx="{x + (x2 - x) * f + k * 5:.0f}" cy="{y + (y2 - y) * f:.0f}" r="5" fill="#f7d03c"/>' for f, k in ((.3, 1), (.62, -1), (.92, 1))) if depth < 3 else ""
    return here + beads + (whisk(x2, y2, a - 17, length * .8, w * .8, depth - 1) + whisk(x2, y2, a + 19, length * .78, w * .8, depth - 1) if depth else "")


ART = f"""{close("#e3dcc9", "#f3efe3")}{whisk(150, 290, -98, 74, 11, 4)}{line("M348 296 C346 250 352 220 350 180", 8, "#7fae5c")}{foliage(346, 256, 38, 118, 64, "#5f9c45", "egg", 0)}{line("M348 256 C340 200 344 130 338 90", 7, "#8fbf5c")}{shaded("tongue", tube((338, 104, 6), (336, 76, 8), (338, 40, 4)), *fur("#e0c04c"), line("M328 50 h20 M328 60 h20 M328 70 h20 M328 80 h20 M328 90 h20", 3, "#a8862c"))}
{shaded("soil", "M-10 343 V286 C100 270 330 274 458 290 V343Z", *fur("#7a5a40"))}<g fill="#a88a6c"><ellipse cx="60" cy="312" rx="16" ry="7"/><ellipse cx="260" cy="306" rx="13" ry="6"/><ellipse cx="400" cy="318" rx="16" ry="7"/></g>"""
save(__file__, ART)
