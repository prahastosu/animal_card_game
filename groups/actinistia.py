"""Coelacanth drifting head-down by its cave: lobed fins on stalks, the fish that was not extinct."""
from _fish import *

BLUE = fur("#3f5f9a")
P = [(-150, 0, 14), (-104, 0, 34), (-30, 0, 47), (40, 0, 48), (92, 4, 40), (124, 10, 24)]
white = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r * 1.3:.1f}" ry="{r}" fill="#e6ecf3"/>' for x, y, r in ((-110, -14, 5), (-84, 10, 6), (-62, -22, 5), (-40, 4, 7), (-24, -28, 5), (0, 22, 6), (8, -12, 6), (30, -30, 5), (36, 8, 5), (-70, 26, 4), (-10, 40, 4), (60, 26, 5), (-128, 8, 4)))
stalk = lambda n, x, y, r, s, t: at(x, y, r, fan(n + "f", 26, 0, 0, 40, 40, far(t), 5) + shaded(n, tube((0, 0, 13), (20, 0, 12), (38, 0, 8)), *t), s)
ART = f"""{deep("#1c2f4f", "#5f7aa8")}{shaded("cave", "M-10 -10 H458 V60 C400 40 360 70 300 48 C240 30 200 60 140 44 C90 34 60 80 44 130 C30 190 50 260 20 343 H-10Z", *fur("#3f4a5c"))}
<g transform="translate(222 190) rotate(16)">{fan("t1", -140, -12, 200, 50, 48, far(BLUE), 5)}{fan("t2", -140, 12, 160, 50, 48, far(BLUE), 5)}{fan("t3", -158, 0, 180, 40, 24, BLUE, 3)}{fan("d1", 26, -42, 244, 50, 46, far(BLUE), 5)}{stalk("d2", -58, -34, 232, .9, far(BLUE))}{stalk("a", -66, 34, 134, .9, far(BLUE))}{stalk("pf2", 62, 36, 64, .9, far(BLUE))}
{shaded("body", tube(*P), *BLUE, white + line("M62 -46 C46 -18 48 18 64 44", 3.6, "#26406e"))}{stalk("p", 40, 18, 138, 1.1, BLUE)}{stalk("v", -26, 42, 122, .95, BLUE)}
{line("M146 16 C128 30 106 34 86 28", 4, "#1f3358")}{look(104, -10, 10, "#e8d87a", "#1f3358")}</g>{bed("#5f6a7c", "#434d5e")}"""
save(__file__, ART)
