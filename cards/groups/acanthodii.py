"""Climatius bristling with fin spines, above and below: a mouthful nobody wanted."""
from _fish import *

P = [(74, 160, 7), (122, 170, 22), (184, 174, 40), (248, 176, 44), (304, 182, 32), (334, 188, 18)]


def spine(n, x, y, r, s, sy=1):
    """Fin web behind a ridged spine."""
    return at(x, y, r, f'<path d="M4 0 L-28 -54 L-34 4Z" fill="{DARK}"/>' + shaded(n, "M10 6 C4 -20 -12 -46 -34 -64 C-26 -38 -18 -14 -14 6Z", *HORN, line("M2 0 C-6 -20 -16 -40 -28 -56", 2, "#a39982")), s, s * sy)


ART = f"""{sea(28)}{bubbles(400, 110)}{ground(tufts=())}{weed(414, 80, "#a39982")}{weed(28, 60, "#a39982")}
<path d="M84 152 C66 130 44 104 14 86 C20 118 36 150 60 172 C52 186 48 196 44 210 C62 202 78 190 90 174Z" fill="{MARK}"/>
{spine("s1", 254, 136, -4, 1.15)}{spine("s2", 152, 152, -8, .95)}
{"".join(spine(f"b{i}", x, y, r, s, -1) for i, (x, y, r, s) in enumerate(((290, 210, 0, .85), (262, 218, 0, .6), (238, 218, 4, .6), (214, 214, 6, .62), (190, 210, 8, .7), (146, 194, 10, .75))))}
{trunk("body", P, STONE, CREAM, "".join(line(f"M{x + (k % 2) * 7} {y} l7 7 l7 -7", 2, MARK) for k, y in enumerate((150, 164, 178, 192)) for x in range(130, 270, 20)))}
{gills(290, 184, 44, DARK, 4, 9)}{line("M348 194 C336 202 324 204 314 200", 3)}{eye(322, 174, 9, False)}"""
save(__file__, ART)
