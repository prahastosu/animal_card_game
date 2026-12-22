"""Beluga sturgeon combing the riverbed: five rows of bony plates, whiskers under a shovel snout."""
from _fish import *

SLATE = fur("#6f7a80")
P = [(66, 150, 8), (118, 160, 20), (184, 170, 35), (252, 186, 38), (310, 206, 29), (352, 226, 15), (390, 246, 6)]
s_ = smooth(P)
plates = "".join(at(round(x + nx * r * o, 1), round(y + ny * r * o, 1), round(degrees(atan2(nx, -ny)), 1), f'<path d="M-9 5 L0 {-h} L10 5 L0 9Z" fill="#dfe0d4" stroke="#4f585e" stroke-width="1.6"/>') for o, h, st in ((.98, 10, 4), (.02, 6, 3)) for x, y, r, nx, ny in s_[6:40:st])
ART = f"""{ripples((40, 60), (260, 50))}{bed("#c9b48a", "#9f8658")}{weed(428, 90)}{blade("t1", 66, 150, -50, 24, 82, 14, far(SLATE))}{blade("t2", 62, 156, 14, 22, 40, 26, far(SLATE), -1)}
{blade("d", 138, 142, 8, 36, 34, 24, far(SLATE))}{blade("a", 132, 180, 12, 30, 28, 20, far(SLATE), -1)}{fan("pf", 292, 226, 50, 50, 26, far(SLATE), 4)}
{trunk("body", P, SLATE, "#eceade", gills(312, 206, 40, "#4f585e"), low=.95, deep=.5)}{plates}{fan("p", 270, 214, 128, 66, 36, SLATE, 5)}{fan("v", 164, 196, 134, 34, 22, SLATE, 3)}
{line("M364 246 q-2 12 -8 20 M356 244 q-2 12 -8 20 M372 248 q0 12 -4 20", 3.4, "#eceade")}<ellipse cx="334" cy="248" rx="11" ry="6" fill="#4f3a3a" transform="rotate(28 334 248)"/>{look(340, 212, 5, "#e8d48c", "#39434a")}
<g fill="#c9b48a"><circle cx="372" cy="284" r="9"/><circle cx="390" cy="278" r="7"/><circle cx="352" cy="286" r="7"/></g>"""
save(__file__, ART)
