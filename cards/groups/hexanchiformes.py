"""Frilled shark, a living-fossil eel of the deep: ruffled gills, three hundred needle teeth."""
from _fish import *

UMBER = fur("#8a6f66")
P = [(24, 262, 3), (74, 236, 13), (124, 238, 22), (186, 244, 28), (242, 214, 31), (284, 164, 33), (322, 124, 30)]
ART = f"""{deep()}{edge("t", P, 0, 20, 24, far(UMBER), rays=0)}{edge("v", P, 6, 28, 18, far(UMBER), side=-1, rays=0)}{blade("d", 150, 214, 2, 32, 24, 22, far(UMBER))}{fan("pf", 270, 214, 74, 40, 26, far(UMBER), 0)}
{trunk("body", P, UMBER, "#b89a8c", "".join(line(f"M{x - 34} {y - 26} C{x - 24} {y - 2} {x - 4} {y + 14} {x + 24} {y + 18}", 9, c) for x, y, c in ((262, 174, "#e09a94"), (274, 160, "#c97a78"), (286, 146, "#e09a94"), (298, 132, "#c97a78"), (310, 118, "#e09a94"))), low=.95, deep=.4)}
{shaded("jaw", "M308 142 C336 160 368 168 396 162 C404 168 398 180 384 182 C350 186 314 172 296 154Z", *far(UMBER))}<path d="M312 128 L398 108 L392 166 C362 164 336 154 314 140Z" fill="#4a1c24"/>
{fangs([(340 + i * 11, 118 - i * 2.2, 11) for i in range(6)], w=2.6)}{fangs([(338 + i * 11, 156 + i * 2.2, -10) for i in range(5)], w=2.6)}
{shaded("head", "M296 100 C318 76 356 74 386 88 C404 96 408 108 398 114 C370 118 344 126 322 142 C300 140 290 118 296 100Z", *UMBER)}{look(352, 98, 7.5, "#a8e0c4", "#3a2a26")}
{at(404, 66, 150, shaded("sq", "M34 0 C20 -14 -8 -14 -22 -8 L-22 8 C-8 14 20 14 34 0Z M34 0 L16 -20 L10 0 L16 20Z", *fur("#e0907a")) + line("M-22 -6 C-34 -12 -42 -4 -54 -10 M-22 -1 C-36 -2 -44 4 -58 2 M-22 6 C-34 10 -42 14 -52 14", 3.4, "#e0907a") + '<circle cx="-14" cy="3" r="3" fill="#1c1410"/>', .6)}"""
save(__file__, ART)
