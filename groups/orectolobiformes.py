"""Whale shark, the biggest fish alive, sieving plankton with a mouth as wide as a doorway."""
from _fish import *

SLATE = fur("#4f7088")
P = [(42, 170, 9), (100, 166, 28), (178, 162, 52), (260, 164, 60), (332, 166, 54), (386, 166, 42)]
dotsy = "".join(dots(P, 4, 3.6, "#e6f0f3", o, 6 + (i % 2) * 2, 48) for i, o in enumerate((.86, .6, .34, .08)))
ART = f"""<rect width="448" height="333" fill="#bfe0ea"/>{ripples((60, 40), (320, 36))}<g transform="translate(50 18) scale(.87)">{blade("t1", 42, 170, -46, 30, 98, 20, far(SLATE))}{blade("t2", 38, 174, 20, 28, 56, 34, far(SLATE), -1)}
{blade("d", 168, 118, -6, 54, 44, 30, far(SLATE))}{blade("d2", 98, 142, -8, 26, 20, 14, far(SLATE))}{fan("pf", 280, 210, 66, 66, 32, far(SLATE), 0)}
{trunk("body", P, SLATE, "#e6f0f3", dotsy + "".join(line(f"M{x} 96 V164", 2.6, "#8fb0c0") for x in range(120, 300, 28)) + gills(306, 168, 58, "#2f4656", 5, 10) + '<path d="M440 158 C404 160 376 170 368 184 C380 200 410 202 440 194Z" fill="#24323c"/><path d="M440 154 C402 156 372 168 362 186" fill="none" stroke="#7fa0b4" stroke-width="5"/>', low=.9, deep=.42)}
{fan("p", 226, 206, 130, 92, 46, SLATE, 0)}{fan("pv", 110, 188, 128, 32, 22, SLATE, 0)}
{look(366, 152, 5.5, "#dfe8ec", "#24323c")}</g>
{"".join(fish(f"y{i}", x, y, 0, .5, fur("#f0c03c")) for i, (x, y) in enumerate(((286, 250), (252, 262), (318, 264), (212, 252))))}<g fill="#f0907a">{"".join(f'<circle cx="{x}" cy="{y}" r="2.6"/>' for x, y in ((426, 140), (436, 164), (424, 184), (438, 196), (430, 116), (420, 210), (440, 130)))}</g>"""
save(__file__, ART)
