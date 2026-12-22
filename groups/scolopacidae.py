"""Eurasian curlew probing the mud for worms with its long down-curved bill."""
from _feather import *

BROWN = fur("#b3946c")
STREAK = "#5f4730"
BODY = [(92, 122, 12), (134, 116, 32), (188, 124, 40), (232, 146, 30)]
NECK = [(222, 146, 24), (262, 168, 13), (290, 190, 12)]
dash = lambda pts, off, st: "".join(line(f"M{x + nx * w * off:.0f} {y + ny * w * off:.0f} l{-7 * ny:.0f} {7 * nx:.0f}", 3.200, STREAK) for x, y, w, nx, ny in smooth(pts)[2::st])
ART = f"""{swell(258, "#b9dde3")}{shaded("mud", "M-10 288 C80 268 200 266 300 274 C360 278 410 290 458 288 V350 H-10Z", "#b8a48a", "#94806a", "#6b5a48", line("M60 304 q20 -8 40 0 M190 312 q20 -8 40 0 M360 310 q20 -8 40 0", 3, "#7a6856"))}
{shank("lf", (196, 154), (226, 212), (216, 278), 14, far(BROWN), "#7a8a94", 1.150)}
{feathers(104, 120, 166, 188, 5, 52, 15, ("#e6dac2", "#8a6e4c"))}
{shaded("body", tube(*BODY), *BROWN, '<path d="M90 146 C140 160 200 172 250 186 V230 H90Z" fill="#f1e8d6"/>' + dash(BODY, -.2, 4) + dash(BODY, -.55, 5))}
{shank("l", (170, 156), (196, 216), (180, 281), 16, BROWN, "#8a9aa4", 1.150)}
{shaded("neck", tube(*NECK), *BROWN, dash(NECK, .3, 3) + dash(NECK, -.4, 3))}
{folded("w", 222, 126, -8, 132, 54, fur("#a08058"), fur("#5a452f"), 5, 3, line("M-20 -10 l-12 3 M-22 6 l-12 3 M-42 -14 l-12 3 M-42 2 l-12 3 M-64 -10 l-12 3", 3, "#efe2c8"))}
{curved("bill", [(306, 204, 6), (344, 226, 4.500), (366, 262, 3.500), (366, 296, 2)], fur("#5a4a44"))}
{at(298, 196, 40, shaded("head", "M-22 2 C-24 -14 -4 -22 10 -16 C22 -10 24 2 16 10 C4 18 -20 18 -22 2Z", *BROWN, dash([(-20, -8, 8), (0, -10, 8), (18, -4, 8)], .2, 4)) + '<path d="M-6 -8 C2 -13 12 -10 16 -5" stroke="#f1e8d6" stroke-width="3" fill="none"/>' + look(5, -2, 4.500, "#2a1a10", STREAK))}
<ellipse cx="366" cy="298" rx="14" ry="4" fill="#5a4a3c"/>{line("M394 294 q8 -10 14 0 t14 -2", 5, "#d98a80")}"""
save(__file__, ART)
