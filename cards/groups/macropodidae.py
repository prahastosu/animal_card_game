"""Red kangaroo upright on tail and big feet, with a joey looking out of the pouch."""
from _mammal import *

FUR = fur("#c5703c")
CREAMY = "#f4dcbd"
BODY = [(166, 222, 48), (186, 176, 46), (214, 132, 34), (238, 98, 21), (252, 74, 15)]
TAIL = [(150, 236, 30), (108, 262, 20), (62, 284, 12), (12, 290, 5)]
HEAD = "M-20 -14 C-10 -28 10 -28 26 -18 C44 -8 60 0 62 10 C60 20 48 22 36 20 C20 22 2 20 -8 16 C-22 12 -26 -4 -20 -14Z"
ART = f"""{ground(**SAND)}
<g transform="translate(18 24) scale(.92)">{tailed("tail", TAIL, FUR)}
<path d="M212 278 C240 270 290 276 304 286 C306 294 300 296 292 296 H214Z" fill="{far(FUR)[1]}"/>
{shaded("af", tube((250, 134, 13), (284, 156, 8), (302, 142, 6)), *far(FUR))}{hand(304, 140, -40, .62, far(fur("#4a352a")))}
{shaded("body", tube(*BODY), *FUR, f'<path d="M262 60 C262 120 256 170 236 210 C228 240 210 268 190 280 L280 280 V60Z" fill="{CREAMY}"/>')}
{at(236, 206, 0, ear("j1", -6, -24, -18, 6, 22, fur("#d98a56"), PINK, .5) + ear("j2", 8, -24, 12, 6, 22, fur("#d98a56"), PINK, .5) + shaded("joey", "M-14 -20 C-6 -30 12 -30 18 -20 C24 -12 32 -8 32 0 C28 8 14 8 6 10 C-8 12 -20 -6 -14 -20Z", *fur("#d98a56")) + '<circle cx="12" cy="-13" r="3" fill="#24170f"/><circle cx="13" cy="-14" r="1" fill="#fff"/>' + nose(30, -3, 4, "#3a2620"))}<path d="M208 212 C220 224 250 222 262 208 C266 226 254 244 234 246 C216 244 206 228 208 212Z" fill="{mix(CREAMY, "#c5703c", .25)}"/>
{shaded("a", tube((224, 130, 16), (252, 170, 9), (280, 168, 6)), *FUR)}{hand(283, 167, 0, .72, fur("#4a352a"))}
{shaded("h", tube((166, 218, 42), (206, 244, 26), (176, 272, 13), (172, 282, 11)), *FUR)}
{shaded("foot", "M154 278 C160 268 180 270 200 276 C228 278 262 278 274 286 C280 294 274 298 264 298 H164 C152 296 150 286 154 278Z", *fur("#8a4f2e"))}{claw(270, 288, 14, 14, 3, "#2f2018")}
{at(262, 62, 4, ear("e2", 0, -20, 16, 9, 40, far(FUR), PINK, .45) + shaded("head", HEAD, *FUR, f'<path d="M-4 24 C10 6 30 6 66 10 V28 H-6Z" fill="{CREAMY}"/>') + ear("e", -10, -18, -14, 10, 44, FUR, "#f0b9b2", .45) + look(18, -7, 5, "#2a1c14", "#2a1c14") + nose(59, 5, 6.500, "#2a1c1a") + line("M56 14 C46 16 38 15 30 13", 2, "#7a4528"), 1.05)}</g>"""
save(__file__, ART)
