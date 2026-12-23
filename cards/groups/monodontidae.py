"""Narwhals surfacing in a gap in the sea ice: the tusk is a single spiralled tooth."""
from _mammal import *

HIDE = fur("#a3abb0")
INKY = "#565f67"
IVORY = ("#fffdf4", "#f3ead4", "#cdbf9d")
BODY = [(60, 292, 26), (112, 252, 45), (176, 208, 51), (232, 172, 43), (262, 152, 32)]
wave = lambda y, c, o=0: f'<path d="M-20 {y} ' + " ".join(f"q28 {-7 if (i + o) % 2 else 7} 56 0" for i in range(9)) + f' V340 H-20Z" fill="{c}"/>'
tusk = lambda n, x, y, x2, y2, w: curved(n, [(x, y, w), ((x + x2) / 2, (y + y2) / 2, w * .7), (x2, y2, 1)], IVORY, "#b8a67e", 2)
ART = f"""{shaded("ice", "M-10 214 L60 196 L120 206 L170 190 L300 200 L350 186 L460 204 V270 H-10Z", "#ffffff", "#e6f1f4", "#b9d3dc", line("M40 220 h50 M330 212 h60", 3, "#c4dbe3"))}{wave(240, "#8cc4d0")}
{tusk("t2", 356, 214, 418, 98, 6)}{shaded("n2", tube((330, 290, 30), (340, 246, 27), (350, 222, 19)), *far(HIDE), spots([(336, 244, 3), (346, 256, 3), (330, 262, 3)], INKY))}{look(356, 226, 3.400, "#1c1614", INKY)}
{tusk("t1", 280, 158, 400, 48, 8)}
{trunk("body", BODY, HIDE, "#eceeed", dots(BODY, 4, 5, INKY, .72, 2) + dots(BODY, 4, 4.500, INKY, .4, 4) + dots(BODY, 5, 3.500, INKY, .08, 6), low=.95)}
{line("M284 160 C276 172 264 176 252 172", 2.800, INKY)}{look(248, 152, 4.600, "#1c1614", INKY)}
{at(196, 224, 66, shaded("f", "M-8 -12 C12 -18 38 -8 48 10 C40 20 20 18 8 14 C-2 14 -10 10 -8 -12Z", *HIDE))}
{wave(262, "#5c9db0", 1)}{line("M40 286 h60 M200 300 h70 M330 288 h60 M120 316 h50", 3, "#a9d8dc")}{shaded("ice3", "M378 262 L404 246 L460 250 V280 H384Z", "#ffffff", "#e6f1f4", "#b9d3dc")}"""
save(__file__, ART)
