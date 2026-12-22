"""Brain coral and staghorn, the stone cities that build tropical reefs."""
from _soft import *

GRN = fur("#8fb84c")


def maze():
    rows = ""
    for k in range(9):
        r = 26 + k * 21
        rows += "M" + " L".join(f"{224 + (r + 8 * sin(a / 9 + k * 2)) * 1.06 * cos(radians(-a)):.0f} {302 + (r + 8 * sin(a / 9 + k * 2)) * sin(radians(-a)):.0f}" for a in range(-6, 188, 5)) + " "
    return line(rows, 9, "#56782a")


def stag(x, y, s, r, colour, tip):
    ends = ((-52, -92), (-22, -120), (14, -134), (52, -100), (70, -62), (-66, -52))
    return at(x, y, r, line("M0 10 C-6 -30 -30 -50 -52 -92 M-10 -40 L-22 -120 M0 0 C4 -50 12 -80 14 -134 M6 -40 C24 -60 40 -70 52 -100 M10 -20 C34 -34 54 -40 70 -62 M-14 -26 L-66 -52", 17, colour) + "".join(f'<circle cx="{a}" cy="{b}" r="9" fill="{tip}"/>' for a, b in ends), s)


ART = f"""{water("#8fd4e4", "#7cc4d6")}{ripples((40, 36), (340, 44))}{stag(88, 292, 1.12, -6, "#d9925c", "#f7e6d3")}{stag(364, 292, 1.12, 8, "#7a8fd9", "#e6ecfb")}
{shaded("brain", "M108 306 C96 200 156 118 226 118 C298 118 354 200 342 306Z", *GRN, maze())}{bed()}{fish("f1", 224, 74, 6, .9, fur("#f7c93c"))}{fish("f2", 282, 54, 2, .7, fur("#f7c93c"))}{fish("f3", 180, 48, 10, .6, fur("#f7c93c"))}"""
save(__file__, ART)
