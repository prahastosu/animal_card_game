"""Nuclearia, cousin of the fungi: a ball of needles hunting along a thread of algae."""
from _germ import *


def nuc(x, y, s, c, n=26):
    w = germ(c)[2]
    sp = "".join(line(f"M0 0 L{q * cos(a):.0f} {q * sin(a):.0f} l{12 * cos(a + .5):.0f} {12 * sin(a + .5):.0f} M{q * cos(a):.0f} {q * sin(a):.0f} l{12 * cos(a - .5):.0f} {12 * sin(a - .5):.0f}", 3, w) for i in range(n) for a in (2 * pi * i / n,) for q in (104 + 22 * (i % 3 - 1),))
    return at(x, y, 0, sp + skin(lobes(0, 0, 58, 5, .06), c, 6, grains(0, 0, 42, 42, 20, 3, w)) + nucleus(-8, -6, 17, "#7a4fa8") + '<circle cx="24" cy="18" r="11" fill="#fff" fill-opacity=".6"/><circle cx="-22" cy="28" r="8" fill="#fff" fill-opacity=".6"/>', s)


alga = rod([(x, 268 + 14 * sin(x / 70), 21) for x in range(-30, 500, 40)], "#5fae5c", 0, 2, 4)
seg = "".join(line(f"M{x} {252 + 14 * sin(x / 70):.0f} v32", 4, "#2f6f3f") for x in range(26, 448, 54))
ART = f"""{close("#dbe9e6", "#edf5f3")}{alga}{seg}{nuc(236, 148, 1.12, "#f0b85c")}{nuc(72, 86, .46, "#f0a08c", 16)}{nuc(396, 78, .46, "#f0a08c", 16)}"""
save(__file__, ART)
