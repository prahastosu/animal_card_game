"""Pyrococcus, the "rushing fireball", swimming at 100 degrees beside a black smoker."""
from _germ import *

smoke = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in ((96, 116, 20, "#4a4a56"), (112, 88, 26, "#5a5a66"), (88, 62, 30, "#4a4a56"), (124, 34, 36, "#5a5a66"), (80, 6, 40, "#4a4a56"), (150, -4, 36, "#5a5a66")))
vent = shaded("vent", "M20 343 C40 290 50 240 66 190 C70 160 72 140 76 126 H118 C122 150 126 170 140 200 C154 250 160 300 186 343Z", *fur("#7a5a4c"), line("M60 230 q20 10 40 2 M80 180 q16 8 34 0 M50 290 q30 12 56 2 M110 262 q16 6 30 -2", 5, "#5a4036") + spots([(90, 214, 7), (118, 240, 6), (72, 268, 7), (130, 300, 8), (100, 320, 6)], "#e8a04c"))
pyro = lambda x, y, s, a: at(x, y, 0, "".join(whip(30 * cos(radians(a + k * 9)), 30 * sin(radians(a + k * 9)), a + k * 9, 104, "#f7b43c", 6, 38, 4) for k in (-2, -1, 0, 1, 2)) + ball_germ(0, 0, 44, "#f0703c", .72, 12), s)
ART = f"""{deep("#101a30", "#4a5a80")}{smoke}<ellipse cx="97" cy="126" rx="21" ry="8" fill="#f7b43c"/>{vent}{pyro(356, 232, 1, 172)}{pyro(284, 88, 1.05, 160)}{pyro(236, 278, .7, 165)}<path d="M150 343 C240 316 360 312 458 324 V343Z" fill="#4a3a38"/>"""
save(__file__, ART)
