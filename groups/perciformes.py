"""Lionfish drifting with every venomous spine on show."""
from _fish import *

RED = "#a83a2c"
WHITE = ("#fffaf2", "#f7e6d3", "#d3b8a0")
P = [(98, 178, 14), (142, 176, 30), (204, 174, 46), (266, 176, 46), (314, 184, 28), (338, 190, 16)]
spines = "".join(line(f"M{x} 140 L{x - 20 - i * 3} {52 + abs(i - 3) * 9}", 5, "#e0a88c") + "".join(line(f"M{x - (20 + i * 3) * k:.0f} {140 - (88 - abs(i - 3) * 9) * k:.0f} l{-(20 + i * 3) * .08:.0f} {-(88 - abs(i - 3) * 9) * .08:.0f}", 7, RED) for k in (.3, .55, .8)) for i, x in enumerate(range(292, 160, -15)))
rays_ = lambda x, y, a0, n, l, st: "".join(at(x, y, a0 + i * st, f'<path d="M0 -5 L{l - abs(i - n / 2) * 6:.0f} 0 L0 5Z" fill="#e8b498"/>' + "".join(line(f"M{l * k:.0f} -3 V3", 6, RED) for k in (.25, .42, .59, .76))) for i in range(n))
ART = f"""{ripples((36, 50), (350, 250))}{coral(50, 310, 1.3, "#e88a7a")}{coral(410, 312, 1.4, "#b88ac4")}{bed()}
{rays_(256, 204, 60, 8, 104, 12)}{spines}{fan("t", 104, 178, 180, 56, 70, WHITE, 5)}{fan("d2", 144, 150, 216, 46, 40, WHITE, 4)}{fan("a", 150, 204, 140, 46, 38, WHITE, 4)}
{shaded("body", tube(*P), *WHITE, rings(P, 4, 1, RED, 4, 50) + rings(P, 8, 2, "#7a2a20", 6, 50))}{rays_(262, 192, 118, 10, 122, 11)}
{line("M352 200 C340 210 324 212 310 206", 3.4, "#7a2a20")}{line("M320 160 l10 -22 M330 208 l4 16 M342 206 l8 12", 5, RED)}{look(312, 170, 9, "#f7e6d3", "#7a2a20")}"""
save(__file__, ART)
