"""Kiwifruit: fuzzy outside, a green sunburst inside."""
from _plant import *

fz = lambda rx, ry: line(" ".join(f"M{rx * cos(radians(a)):.0f} {ry * sin(radians(a)):.0f} l{6 * cos(radians(a + 14)):.0f} {6 * sin(radians(a + 14)):.0f}" for a in range(0, 360, 7)), 2.6, "#a8845c")
whole = lambda n, x, y, r, s: at(x, y, r, fz(52, 66) + oval(n, 0, 0, 53, 67, fur("#96703f"), spots([(-20, 20, 2), (10, 34, 2), (20, -8, 2), (-8, -20, 2), (-28, -10, 2), (4, 6, 2)], "#7a5830")) + '<ellipse cy="62" rx="10" ry="6" fill="#5f4224"/>', s)
rays = "".join(f'<path d="M{30 * cos(radians(a - 5)):.0f} {27 * sin(radians(a - 5)):.0f} L{74 * cos(radians(a)):.0f} {68 * sin(radians(a)):.0f} L{30 * cos(radians(a + 5)):.0f} {27 * sin(radians(a + 5)):.0f}Z" fill="#c6e67c"/>' for a in range(0, 360, 20))
seeds = "".join(at(d * cos(radians(a)), d * .91 * sin(radians(a)), a + 90, '<ellipse rx="3.400" ry="6.500" fill="#1f1a12"/>') for i, a in enumerate(range(0, 360, 12)) for d in ((44, 52)[i % 2],))
cut_ = at(262, 204, 0, fz(98, 90) + f'<ellipse rx="98" ry="90" fill="#96703f"/><ellipse rx="91" ry="83" fill="#8fc43c"/><ellipse rx="80" ry="73" fill="#a3d64c"/>{rays}<ellipse rx="30" ry="25" fill="#f3f7cf"/>{seeds}')
ART = f"""{close("#e9e3cd", "#f6f2e4")}{line("M-10 26 C100 50 260 10 460 40", 11, "#8a6a48")}{heart(110, 60, 200, 1, "#4f8f42")}{heart(350, 50, 160, 1.05, "#5f9c45")}{line("M96 34 C94 60 92 80 92 104", 5, "#8a6a48")}{whole("k1", 92, 160, 6, 1)}{whole("k2", 392, 262, 74, .9)}{cut_}{whole("k3", 70, 282, 80, .8)}"""
save(__file__, ART)
