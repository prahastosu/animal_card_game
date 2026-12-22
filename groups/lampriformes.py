"""Giant oarfish, longest bony fish, hanging upright in the gloom with its red crest up."""
from _fish import *

SILVER = ("#eef3f5", "#c3d0d8", "#8a9ca8")
P = [(70, 322, 3), (116, 274, 13), (86, 216, 19), (128, 164, 23), (204, 156, 25), (246, 200, 26), (306, 214, 27), (344, 170, 28), (350, 126, 25)]
ART = f"""{deep("#1f3f66", "#5f86b0")}{edge("d", P, 2, 76, lambda t: 15 + 3 * sin(t * 40), fur("#e0402c"), rays=2)}
{"".join(line(f"M{346 + i * 3} {104 - i * 1} C{330 - i * 5} {70 - i * 4} {306 - i * 2 + i * 8} {34 - i * 2} {286 + i * 22} {28 - (i % 2) * 8}", 4, "#e0402c") + f'<circle cx="{286 + i * 22}" cy="{28 - (i % 2) * 8}" r="6" fill="#f0705c"/>' for i in range(5))}
{shaded("body", tube(*P), *SILVER, "".join(dots(P, 4, 4, "#5f7a8c", o, 6 + i * 2, 74, 1.6) for i, o in enumerate((.5, 0, -.45))))}
{line("M346 176 C338 220 350 262 340 300", 4, "#e0402c")}<ellipse cx="340" cy="304" rx="8" ry="12" fill="#f0705c"/>
{shaded("head", "M326 132 C324 108 338 94 356 96 C376 98 388 112 390 124 C392 134 382 142 370 146 C352 154 330 150 326 132Z", *SILVER)}{line("M390 126 C382 132 374 134 366 132", 3, "#5f7a8c")}{look(358, 116, 8, "#f3f1e6", "#3f5464")}{fan("p", 330, 150, 150, 26, 22, fur("#e0402c"), 3)}"""
save(__file__, ART)
