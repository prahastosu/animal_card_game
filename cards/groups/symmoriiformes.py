"""Stethacanthus showing off its anvil: a brush of teeth on its back and another on its forehead."""
from _fish import *

P = [(66, 184, 7), (118, 178, 22), (186, 174, 36), (250, 172, 36), (304, 168, 28), (346, 172, 14)]
bristle = lambda pts, h: "".join(f'<path d="M{x - 4} {y + 3} L{x} {y - h} L{x + 4} {y + 3}Z" fill="{DARK}"/>' for x, y in pts)
ART = f"""{sea(24)}{bubbles(402, 120)}{ground(tufts=())}{caudal("t", 72, 184, 0, 52, 72, 66, .4, STONE_FAR, 0)}{fan("pf", 268, 196, 62, 56, 28, STONE_FAR, 0)}
{bristle([(x, 74 - abs(x - 218) * .06) for x in range(168, 270, 8)], 11)}{shaded("anvil", "M196 146 C200 122 194 104 162 92 C154 84 158 72 170 72 C200 66 238 66 266 74 C278 78 278 90 268 94 C244 104 240 122 246 146Z", *HORN, line("M206 134 C208 116 206 104 194 92 M234 134 C232 116 236 104 246 92", 3, "#a39982"))}
{trunk("body", P, STONE, CREAM, gills(286, 172, 36, DARK, 5, 9), low=.95, deep=.46)}{bristle([(x, 144 + (x - 306) * .26) for x in range(294, 336, 7)], 9)}
{at(232, 196, 0, line("M0 0 C-24 12 -50 30 -84 38", 5, DARK) + shaded("p", "M14 -4 C2 22 -22 46 -52 56 C-46 32 -34 10 -18 -4Z", *STONE))}{fan("pv", 150, 196, 132, 34, 22, STONE, 0)}
{line("M356 180 C342 188 328 190 314 186", 3)}{fangs([(346, 185, 6), (336, 188, 6), (326, 189, 6)], w=2.6)}{eye(326, 162, 7)}"""
save(__file__, ART)
