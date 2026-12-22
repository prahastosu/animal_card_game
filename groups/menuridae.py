"""Superb lyrebird mid-song, its lyre-shaped tail thrown forward over its back."""
from _feather import *

BROWN = fur("#7a6050")
lyre = lambda s: line(f"M150 196 C{150 - s * 30} 130 {150 - s * 100} 110 {150 - s * 96} 50 C{150 - s * 92} 26 {150 - s * 70} 24 {150 - s * 62} 40", 15, "#b8703c") + line(f"M150 196 C{150 - s * 30} 130 {150 - s * 100} 110 {150 - s * 96} 50", 4, "#f1dcb8")
lace = "".join(line(f"M150 196 Q{150 + a * .5:.0f} {130 - abs(a) * .1:.0f} {150 + a} {40 + abs(a) * .28:.0f}", 6, ("#d9d0c4", "#c4b8aa")[i % 2]) for i, a in enumerate(range(-72, 73, 16)))
ART = f"""{ground(**FOREST)}{lace}{lyre(1)}{lyre(-1)}
{shank("lf", (216, 226), (238, 256), (246, 288), 16, far(BROWN), "#4f4a48", 1.25)}
{shaded("body", tube((146, 198, 18), (174, 204, 36), (214, 196, 43), (252, 174, 30)), *BROWN)}
{shank("l", (190, 232), (206, 260), (198, 291), 19, BROWN, "#6b6562", 1.25)}
{folded("w", 238, 190, 4, 112, 54, fur("#8a5a3c"), fur("#5a4234"), 4, 2)}{shaded("neck", tube((244, 178, 27), (274, 152, 16), (292, 124, 14)), *fur("#8f7a6b"))}
{at(300, 116, -22, bill("b", 20, 2, 0, 34, 13, fur("#4a4442"), gape=24) + shaded("head", "M-26 6 C-28 -16 -6 -24 12 -18 C26 -12 28 4 18 14 C4 22 -22 22 -26 6Z", *BROWN) + look(8, -4, 6, "#2a1a12", "#5f7488"))}
<g fill="#8a6a4c"><ellipse cx="366" cy="92" rx="7" ry="5"/><ellipse cx="396" cy="66" rx="7" ry="5"/><ellipse cx="414" cy="110" rx="7" ry="5"/></g>{line("M372 90 V62 q10 2 12 12 M402 64 V36 q10 2 12 12 M420 108 V82 q8 2 10 10", 3, "#8a6a4c")}"""
save(__file__, ART)
