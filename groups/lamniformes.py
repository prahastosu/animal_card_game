"""Great white shark breaching: straight up out of the sea with its mouth open."""
from _feather import swell
from _fish import *

GREY = fur("#7a8894")
WHITE = "#f4f3ee"
P = [(-150, 0, 14), (-90, -4, 38), (-10, -6, 54), (60, -4, 46), (112, -10, 26), (142, -14, 9)]
ART = f"""{swell(244, "#7fc0d0")}<g transform="translate(212 178) rotate(-62)">{blade("d", -6, -52, 0, 62, 58, 40, far(GREY))}{fan("pf", 14, 26, 118, 74, 38, far(GREY), 0)}
{shaded("jaw", "M46 22 C64 52 92 58 118 42 C122 36 118 30 110 30 L60 0Z", *fur(WHITE, .5, .16))}<path d="M132 -4 C110 0 84 4 64 12 C70 34 90 42 112 34 C112 20 120 8 132 -4Z" fill="#9c3a44"/><path d="M70 14 C76 30 92 36 108 30 C104 22 88 16 70 14Z" fill="#c9606a"/>
{trunk("body", P, GREY, None, f'<path d="M-170 14 C-90 12 -10 16 60 6 C96 0 124 -2 160 -6 V90 H-170Z" fill="{WHITE}"/><path d="M62 14 C82 4 108 0 136 -4 L140 50 H60Z" fill="#9c3a44"/>' + gills(46, 2, 44, "#4f5a64", 5, 9))}
{shaded("jaw2", "M48 26 C64 54 92 60 118 44 C122 38 120 32 114 32 C96 44 74 38 62 14Z", *fur(WHITE, .5, .16))}<path d="M66 16 C72 34 90 40 110 32 C100 22 82 16 66 16Z" fill="#c9606a"/>
{fangs([(76, 9, 11), (87, 6, 12), (98, 3, 12), (109, 1, 12), (120, -1, 10)], w=5)}{"".join(at(x, y, r, '<path d="M-4 0 L0 -11 L4 0Z" fill="#f6f3ea"/>') for x, y, r in ((72, 32, 24), (82, 39, 12), (93, 41, 0), (104, 38, -14), (113, 33, -24)))}
{shaded("p", "M16 26 C0 56 -30 84 -66 94 C-58 62 -44 38 -20 22Z", *GREY)}<circle cx="98" cy="-18" r="6" fill="#14181c"/><circle cx="100" cy="-20" r="1.8" fill="#fff"/><circle cx="128" cy="-13" r="2.2" fill="#4f5a64"/></g>
<path d="M70 268 C76 226 96 216 104 238 C112 196 138 190 146 226 C160 206 180 210 186 236 C204 214 226 222 232 246 C246 236 256 246 260 268Z" fill="#eef9fa"/>{swell(262, "#5fa8bc", 1)}
<g fill="#eef9fa">{"".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in ((62, 214, 5), (84, 184, 4), (48, 186, 3), (262, 218, 5), (286, 196, 4), (276, 236, 4), (110, 168, 3)))}</g>{line("M40 296 h60 M190 304 h80 M340 288 h60", 3, "#b9e0e8")}"""
save(__file__, ART)
