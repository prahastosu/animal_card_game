"""Thrips, two millimetres long, drying wings that are mostly fringe."""
from _bug import *

YEL = fur("#f0c040")
P = [(0, -10, 15), (0, 30, 18), (0, 80, 14), (0, 126, 5)]


def plumed(x, y, r, n):
    fringe = line(" ".join(f"M{a} -3 l12 -{20 - abs(a - 60) * .12:.0f} M{a} 3 l14 {26 - abs(a - 60) * .12:.0f}" for a in range(16, 126, 7)), 2, "#7a6a54")
    return at(x, y, r, fringe + shaded(n, "M0 -4 C40 -9 90 -8 128 0 C90 8 40 9 0 4Z", *fur("#a8906c")))


half = plumed(10, -24, -8, "w2") + plumed(12, -40, -34, "w1") + line("M7 -92 L16 -112 L20 -134 L30 -154", 6, "#7a5a20") + legs([[(12, -58), (38, -78), (42, -102)], [(13, -22), (42, 6), (50, 30)], [(12, -8), (36, 34), (42, 66)]], 7, YEL)
ART = f"""<rect width="448" height="333" fill="#e8a4cc"/>{line(" ".join(f"M224 460 L{x} -20" for x in range(-300, 760, 66)), 5, "#d98abb")}<g fill="#f7dc6c">{"".join(f'<circle cx="{x}" cy="{y}" r="8"/>' for x, y in ((50, 60), (76, 250), (396, 270), (404, 70), (110, 300), (360, 300), (30, 180)))}</g>
{at(224, 178, 14, f'''{flip(half)}{shaded("body", tube(*P), *YEL, line(" ".join(f"M-22 {y} q22 8 44 0" for y in range(4, 124, 13)), 4, "#a87c1c"))}{shaded("chest", tube((0, -56, 12), (0, -34, 17), (0, -12, 14)), *YEL)}{oval("head", 0, -80, 12, 15, YEL)}{facet(-10, -86, 5, 6, "#5f1c1c")}{facet(10, -86, 5, 6, "#5f1c1c")}''', 1.04)}"""
save(__file__, ART)
