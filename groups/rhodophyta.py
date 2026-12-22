"""Red seaweeds of deep blue water: feathery fronds, a nori-like sheet and pink crust that cements reefs."""
from _plant import *


def red(x, y, a, length, w, c):
    if length < 15:
        return ""
    x2, y2 = x + length * cos(radians(a)), y + length * sin(radians(a))
    kids = "".join(red(x + (x2 - x) * f, y + (y2 - y) * f, a + k * 38, length * .52, w * .62, c) for f, k in ((.35, 1), (.55, -1), (.75, 1), (.9, -1)))
    return kids + line(f"M{x:.0f} {y:.0f} L{x2:.0f} {y2:.0f}", round(w, 1), c)


ART = f"""{water("#4f9cb8", "#3f8aa8")}{ripples((50, 40), (330, 50))}{red(150, 296, -100, 150, 12, "#c9304a")}{red(196, 300, -66, 128, 11, "#e0506a")}
{shaded("sheet", "M330 300 C300 250 262 236 280 190 C290 160 276 130 306 108 C326 92 338 118 356 104 C384 90 404 120 394 150 C390 172 410 190 394 220 C382 250 356 262 344 300Z", *fur("#8a2f56"), line("M336 290 C330 230 316 180 322 128 M340 280 C350 230 366 190 372 134", 4, "#b8587f"))}
{shaded("rock", "M-10 343 V292 C40 270 90 278 140 290 C220 296 300 282 458 296 V343Z", *fur("#7f7a88"))}<g fill="#f0a8c0"><path d="M20 296 C30 276 58 280 66 288 C84 280 100 292 94 304 C70 316 30 314 20 296Z"/><path d="M232 306 C246 290 270 296 280 302 C300 298 312 310 300 320 C276 328 238 324 232 306Z"/></g>{fish("f", 70, 110, 6, .9, fur("#f7c93c"))}{fish("f2", 104, 78, 8, .7, fur("#f7c93c"))}"""
save(__file__, ART)
