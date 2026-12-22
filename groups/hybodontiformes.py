"""Hybodus about to crunch an ammonite: horned male, a sharp spine in front of each back fin."""
from _fish import *

P = [(66, 142, 8), (116, 146, 23), (180, 148, 40), (246, 152, 42), (302, 162, 34), (346, 174, 18)]
spike = lambda x, y, r, s: at(x, y, r, shaded(f"k{x}", "M7 6 C4 -20 -8 -46 -26 -62 C-20 -36 -12 -14 -10 6Z", *HORN), s)
coil = "".join(line(f"M{(12 + i * .9) * cos(radians(i * 24)):.1f} {(12 + i * .9) * sin(radians(i * 24)):.1f} L{(20 + i * 1.1) * cos(radians(i * 24)):.1f} {(20 + i * 1.1) * sin(radians(i * 24)):.1f}", 2, "#776c57") for i in range(15))
AMMO = shaded("am", "M0 -34 A34 34 0 1 1 -34 0 C-34 -10 -44 -18 -52 -18 C-44 -36 -20 -36 0 -34Z", *HORN, '<circle r="17" fill="none" stroke="#8c826c" stroke-width="4"/><circle r="7" fill="#8c826c"/>' + coil) + line("M-50 -22 q-12 -2 -16 -10 M-50 -16 q-14 2 -20 -2 M-46 -10 q-12 8 -20 6", 4, "#8c826c")
ART = f"""{sea(22)}{ground(tufts=())}<g transform="translate(38 14) scale(.9)">{blade("t1", 66, 142, -52, 26, 84, 14, STONE_FAR)}{blade("t2", 62, 146, 14, 26, 44, 30, STONE_FAR, -1)}
{blade("d1", 224, 112, 0, 52, 56, 34, STONE_FAR)}{spike(248, 114, 4, 1)}{blade("d2", 128, 126, -6, 38, 40, 24, STONE_FAR)}{spike(146, 128, 0, .75)}
{fan("pf", 276, 186, 58, 60, 34, STONE_FAR, 0)}{trunk("body", P, STONE, CREAM, gills(288, 160, 42, DARK, 5, 9) + rings(P, 9, 3, MARK, 6, 34, top=1.1, bottom=.15), low=.92, deep=.48)}
{fan("p", 228, 186, 126, 74, 42, STONE, 0)}{fan("pv", 138, 172, 130, 36, 24, STONE, 0)}
<path d="M364 184 C346 202 326 204 306 196 C318 188 344 184 360 178Z" fill="#4a4030"/>{fangs([(352, 184, 7), (342, 187, 7), (332, 190, 7), (346, 199, -5), (334, 202, -5)], w=2.8)}
{spike(312, 136, 14, .34)}{eye(328, 158, 7)}</g>{at(396, 262, 0, AMMO)}{bubbles(398, 104)}"""
save(__file__, ART)
