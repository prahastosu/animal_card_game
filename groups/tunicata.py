"""Sea squirts on a rock, one squeezed and squirting: our closest cousins without a backbone."""
from _fish import *


def squirt(n, x, y, s, rot, tones, dark):
    return at(x, y, rot, shaded(n, "M-30 0 C-44 -40 -44 -84 -30 -112 C-36 -122 -36 -132 -30 -138 C-20 -144 2 -144 10 -136 C14 -130 14 -122 10 -114 C14 -106 18 -98 22 -92 C28 -98 40 -96 48 -88 C54 -80 52 -68 44 -64 C38 -44 38 -20 30 0 C14 10 -14 10 -30 0Z", *tones, line("M-22 -96 C-28 -60 -26 -30 -18 -6 M-4 -100 C-6 -60 -4 -30 0 -4 M14 -84 C16 -54 16 -30 14 -6", 4, tones[2])) + f'<ellipse cx="-10" cy="-137" rx="17" ry="7" fill="{dark}"/><ellipse cx="46" cy="-78" rx="7" ry="11" fill="{dark}" transform="rotate(-24 46 -78)"/>', s)


ART = f"""{ripples((30, 44), (330, 70))}{bed()}{weed(30, 90)}{weed(48, 60, "#8fb85c")}{weed(424, 100)}
{line("M294 142 C320 122 350 118 384 126 M296 148 C322 138 346 140 366 152", 5, "#ffffff")}
{squirt("c", 116, 268, .85, -10, fur("#e8a03c"), "#8a4a1c")}{squirt("b", 316, 270, .7, 12, fur("#b06ac0"), "#5a2c6b")}{squirt("a", 214, 268, 1.3, 0, fur("#4f9fd9"), "#1c4a7a")}
{rock("r", 216, 282, 2.1)}<g fill="#6b635e"><ellipse cx="140" cy="306" rx="16" ry="5"/><ellipse cx="280" cy="300" rx="20" ry="5"/></g>"""
save(__file__, ART)
