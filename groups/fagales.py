"""Oak in October: acorns in their scaly cups, a jay's or squirrel's forgotten ones becoming the next wood."""
import re

from _plant import *


def oak(x, y, r, s, c):
    d = "M0 0 C-10 -8 -20 -8 -24 -18 C-26 -30 -16 -32 -16 -38 C-32 -34 -44 -44 -42 -58 C-38 -70 -26 -66 -22 -70 C-38 -72 -48 -86 -42 -98 C-34 -108 -24 -100 -18 -102 C-28 -112 -28 -126 -18 -132 C-10 -134 -4 -138 0 -142"
    pts = re.findall(r"(-?\d+) (-?\d+)", d)
    right = "M" + f"{pts[0][0]} {pts[0][1]} " + " ".join(("C" if i % 3 == 0 else "") + f"{-int(a)} {b}" for i, (a, b) in enumerate(pts[1:]))
    rib = mix(c, "#ffffff", .4)
    return at(x, y, r, f'<path d="{d}Z" fill="{c}"/><path d="{right}Z" fill="{mix(c, "#3a1a0a", .18)}"/>' + line("M0 14 V-128 M0 -26 L-18 -20 M0 -26 L18 -20 M0 -44 L-32 -56 M0 -44 L32 -56 M0 -76 L-32 -92 M0 -76 L32 -92 M0 -106 L-14 -122 M0 -106 L14 -122", 3.4, rib), s)


acorn = lambda n, x, y, r, s: at(x, y, r, line("M0 -34 C-2 -52 4 -62 0 -78", 6, "#7a5a3c") + shaded(n, "M-28 -10 C-32 30 -14 54 0 62 C14 54 32 30 28 -10Z", *fur("#b8843c"), shine("M-16 8 C-16 22 -12 32 -6 40", 6, .4)) + shaded(n + "c", "M-36 -2 C-40 -30 -16 -40 0 -40 C16 -40 40 -30 36 -2 C20 8 -20 8 -36 -2Z", *fur("#7a5a3c"), "".join(f'<path d="M{a + (j % 2) * 7 - 7} {b} q7 8 14 0" fill="none" stroke="#a8845c" stroke-width="3"/>' for j, b in enumerate(range(-34, 6, 9)) for a in range(-42, 44, 14))), s)
ART = f"""{close("#f3e0c4", "#faf0df")}{oak(110, 90, -128, 1.1, "#c9702c")}{oak(330, 86, 130, 1.1, "#d9943c")}{oak(224, 70, 186, .94, "#e0a83c")}{stalk([(-10, 40), (110, 74), (224, 58), (340, 74), (460, 44)], 13, "#6f5642")}{oak(70, 70, -20, .62, "#8fa84c")}{oak(380, 62, 24, .6, "#8fa84c")}{acorn("a1", 172, 168, 10, 1.25)}{acorn("a2", 280, 172, -12, 1.2)}{at(370, 296, 78, acorn("a3", 0, 0, 0, .8))}"""
save(__file__, ART)
