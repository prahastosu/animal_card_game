"""Coconut palm leaning over the lagoon, one nut already afloat to find another island."""
from _plant import *
from _feather import swell

T = [(120, 306, 17), (150, 240, 11), (196, 170, 10), (236, 104, 10)]
fr = "".join(feather_leaf([(238, 98), (238 + dx * .5, 98 + dy * .5 - 34), (238 + dx, 98 + dy)], 38, 9, c, 1, 58, 6, kind="strap") for dx, dy, c in ((-150, 50, "#3f7a3c"), (150, 56, "#3f7a3c"), (-160, -10, "#4f8f42"), (164, -4, "#4f8f42"), (-96, -58, "#5f9c45"), (104, -56, "#5f9c45"), (-88, 86, "#6fae4c"), (92, 92, "#6fae4c")))
nut = lambda n, x, y, r: ball(n, x, y, r, fur("#8a5c34"))
ART = f"""<rect width="448" height="333" fill="#c9e8f3"/><circle cx="62" cy="60" r="28" fill="#f7d95c"/>{swell(222, "#5fc0cc")}{swell(248, "#7fd3d9", .8)}<path d="M-10 296 C60 270 190 268 262 300 C280 312 270 330 240 343 H-10Z" fill="#f3dfae"/><path d="M-10 310 C60 288 170 286 230 306 C250 318 240 334 220 343 H-10Z" fill="#e6cc92"/>{shaded("trunk", tube(*T), *fur("#b08a5c"), rings(T, 2, 1, "#86643c", 1, 30))}{fr}{nut("n1", 222, 118, 17)}{nut("n2", 252, 122, 18)}{nut("n3", 238, 138, 16)}{at(356, 268, 14, nut("n4", 0, 0, 24) + '<path d="M0 -22 C-4 -36 -14 -44 -22 -48 C-6 -52 4 -40 4 -24 C10 -38 20 -42 30 -40 C24 -30 14 -26 4 -22Z" fill="#6fae4c"/>')}<path d="M318 280 q18 -12 38 0 t38 0 V292 H318Z" fill="#7fd3d9"/>{line("M318 280 q18 -12 38 0 t38 0", 4, "#ffffff")}"""
save(__file__, ART)
