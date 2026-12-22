"""Platybelodon: a lower jaw drawn out into a wide shovel with flat tusks at its end."""
from _mammal import *

BODY = [(82, 180, 38), (128, 166, 58), (186, 166, 60), (242, 156, 52), (276, 142, 40)]
HEAD = "M-38 -26 C-32 -54 0 -60 28 -48 C52 -40 72 -24 92 -8 C98 2 92 12 80 12 C58 14 40 22 20 28 C-4 34 -30 28 -40 8Z"
SHOVEL = "M-6 14 C20 18 50 34 80 58 C96 70 112 78 128 80 C132 88 124 96 110 94 C80 92 46 74 14 52 C-2 42 -14 30 -6 14Z"
TRUNK = [(74, -4, 17), (104, 16, 15), (126, 44, 13), (136, 68, 11)]
ART = f"""{ground()}
<g transform="translate(4 29) scale(.9)">{line("M50 160 C34 190 34 212 38 232", 5, "#766d59")}<path d="M33 226 L41 226 L46 252 L30 250Z" fill="#554d40"/>
{column("hf", (120, 210), (128, 250), (126, 287), 27, True)}{column("ff", (258, 200), (268, 246), (266, 287), 26, True)}
{trunk("body", BODY, marks=line("M150 122 q-12 40 4 80 M196 120 q-10 40 4 80", 3, MARK), low=1.0)}
{column("h", (94, 212), (100, 254), (96, 291), 33)}{column("f", (228, 204), (238, 250), (234, 291), 31)}
{at(306, 126, 0, shaded("shovel", SHOVEL, "#a39982", "#8c826c", "#665d4b") + '<path d="M104 72 L138 78 Q146 84 142 94 L112 95Z" fill="#f6f3ea" stroke="#b9ae97" stroke-width="1.500"/>' + line("M124 76 L128 94", 1.600, "#b9ae97") + shaded("trunk", tube(*TRUNK), *STONE, rings(TRUNK, 4, 1, MARK, 8)) + shaded("head", HEAD, *STONE) + shaded("ear", "M-28 -24 C-4 -34 12 -18 8 10 C4 32 -14 50 -26 40 C-40 26 -46 -12 -28 -24Z", "#a39982", "#8c826c", "#665d4b") + claw(66, 12, 52, 30, 5, "#f6f3ea") + eye(36, -18, 5))}</g>"""
save(__file__, ART)
