"""Sea apple, the gaudy sea cucumber, licking plankton off its feathery arms one at a time."""
from _soft import *

PUR = fur("#6f5cc0")
P = [(96, 268, 16), (130, 236, 44), (194, 200, 62), (258, 160, 54), (292, 134, 34)]
s = smooth(P)
rows = "".join(line("M" + " L".join(f"{x + nx * r * k:.0f} {y + ny * r * k:.0f}" for x, y, r, nx, ny in s[3:]), 11, "#e8405c") + spots([(x + nx * r * k, y + ny * r * k, 4) for x, y, r, nx, ny in s[4::3]], "#f7e04c") for k in (-.62, 0, .62))
feet = line("M112 282 l-6 18 M136 280 l-2 22 M164 268 l2 32 M194 260 l4 40 M224 238 l10 60", 6, "#f7e04c")
crown_ = "".join(at(0, 0, a, frond([(0, 0), (4, -34), (-2, -66), (6, -96 + abs(a - 6) * .1)], 26, c, 6, 3, .7, blunt=.4)) for a, c in ((-88, "#f7c94c"), (-58, "#fff3d0"), (-28, "#f7c94c"), (6, "#fff3d0"), (40, "#f7c94c"), (74, "#fff3d0"), (106, "#f7c94c")))
ART = f"""{water("#7fcad9", "#6cbacb")}{ripples((40, 40), (180, 60))}{coral(410, 306, 1.4, "#f0904c")}{rock("r", 180, 306, 1.5)}{bed()}{feet}{at(306, 122, 48, crown_, .98)}{shaded("body", tube(*P), *PUR, rows)}{at(306, 122, 48, '<ellipse cy="2" rx="30" ry="13" fill="#e8405c"/><ellipse cy="0" rx="13" ry="6" fill="#5f1830"/>' + line("M6 -2 C30 -30 34 -46 10 -40 C0 -38 -4 -20 0 -2", 7, "#fff3d0"))}<g fill="#ffffff">{"".join(f'<circle cx="{x}" cy="{y}" r="3"/>' for x, y in ((250, 60), (300, 30), (380, 40), (420, 100), (424, 170), (230, 90)))}</g>"""
save(__file__, ART)
