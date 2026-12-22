"""Acanthostega clambering through sunken branches: real legs, eight toes, still a water animal."""
from _fish import *

P = [(40, 172, 8), (92, 186, 15), (152, 188, 25), (218, 178, 32), (276, 164, 27), (310, 156, 20)]
fingers = lambda n, x, y, r, t, s=1.0: at(x, y, r, "".join(at(0, 0, -56 + i * 16, f'<path d="{tube((0, 0, 6), (15, 0, 4.4), (28 - abs(i - 3.5) * 2, 0, 3.4))}" fill="{t[1 + i % 2]}"/>') for i in range(8)), s)
ART = f"""{sea(24)}{bubbles(410, 92)}{ground(tufts=())}{weed(30, 80, "#b3aa99")}{weed(426, 120, "#b3aa99")}
{shaded("log", "M-10 262 C120 230 300 260 458 214 V240 C300 286 120 260 -10 290Z", "#b7ad9b", "#978d7a", "#746b59", line("M40 268 q60 -10 120 -6 M260 262 q70 -6 130 -20", 3, "#746b59"))}{line("M356 244 C376 206 372 170 392 140 M376 196 L350 176", 12, "#978d7a")}
{edge("d", P, 0, 26, 24, STONE_FAR, rays=2)}{edge("a", P, 0, 18, 22, STONE_FAR, side=-1, rays=2)}
{fingers("ff", 320, 226, 14, STONE_FAR, .9)}{shaded("af", tube((280, 178, 15), (314, 198, 11), (318, 226, 8)), *STONE_FAR)}{fingers("lff", 188, 244, 20, STONE_FAR, .9)}{shaded("lf", tube((168, 200, 14), (202, 216, 11), (188, 242, 8)), *STONE_FAR)}
{trunk("body", P, STONE, CREAM, rings(P, 6, 2, MARK, 8, 44, top=1.1, bottom=.2), low=.96, deep=.46)}
{fingers("fh", 128, 244, 24, STONE, 1.05)}{shaded("l", tube((144, 200, 18), (112, 220, 13), (126, 244, 9)), *STONE)}{fingers("f", 262, 238, 16, STONE, 1.1)}{shaded("arm", tube((254, 184, 20), (276, 212, 14), (260, 238, 10)), *STONE)}
{shaded("head", "M288 136 C312 120 350 124 372 140 C384 150 384 160 372 166 C346 176 312 182 294 178 C278 166 276 148 288 136Z", *STONE)}{line("M380 156 C360 166 336 170 314 166", 3.2)}{fangs([(366, 161, 5), (354, 165, 5), (342, 167, 5)], w=2.2)}{eye(332, 136, 7)}<circle cx="370" cy="146" r="2.2" fill="{INK}"/>"""
save(__file__, ART)
