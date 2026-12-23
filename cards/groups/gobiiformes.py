"""Mudskipper out on the mudflat, propped on its elbows, flag fin up: a fish that would rather walk."""
from _feather import swell
from _fish import *

MUDDY = fur("#8a7a58")
P = [(66, 254, 8), (116, 262, 15), (178, 252, 23), (240, 226, 30), (294, 198, 34), (328, 188, 27)]
dotty = dots(P, 4, 3.2, "#5fc0e8", .4, 8, 44) + dots(P, 5, 3, "#5fc0e8", -.05, 10, 44)
root = lambda x, b: line(f"M{x} 170 C{x + b} 180 {x + b * 1.4:.0f} 210 {x + b * 1.5:.0f} 250", 8, "#7a6248")
ART = f"""{line("M388 0 V180", 18, "#8a6e50")}{root(384, 40)}{root(390, -34)}{leaf(400, 40, 20, 1.1)}{leaf(378, 70, 160, 1.1)}{swell(226, "#b9d9dc")}
<path d="M0 262 C80 250 200 262 280 252 C350 246 400 254 448 248 V333 H0Z" fill="#94806a"/><path d="M0 262 C80 250 200 262 280 252 C350 246 400 254 448 248 V262 C400 268 350 260 280 266 C200 276 80 264 0 276Z" fill="#b09a80"/>{line("M30 292 q24 -8 48 0 M150 310 q24 -8 48 0 M360 288 q24 -8 48 0", 3, "#7a6856")}
{fan("t", 74, 254, 184, 44, 44, far(MUDDY), 5)}{edge("d1", P, 26, 40, lambda t: 16 + 40 * t if t < .9 else 48, fur("#4f8fb8"), rays=3)}{edge("d2", P, 12, 24, 24, fur("#4f8fb8"), rays=3)}
{shaded("af", tube((302, 218, 13), (322, 242, 10), (318, 262, 7)), *far(MUDDY))}{fan("pf", 316, 262, 24, 34, 32, far(MUDDY), 4)}{trunk("body", P, MUDDY, "#e6dcc0", dotty, low=.98, deep=.46)}
{shaded("arm", tube((268, 224, 17), (288, 254, 13), (276, 278, 9)), *MUDDY)}{fan("pw", 274, 278, 18, 46, 42, MUDDY, 5)}
{line("M352 196 C340 210 318 214 300 208", 3.6, "#4f4430")}{shaded("e2", tube((336, 166, 10), (338, 156, 12)), *far(MUDDY))}{shaded("e1", tube((314, 164, 13), (316, 150, 15)), *MUDDY)}{look(320, 148, 8.5, "#f0d88c", "#3a3020")}
{line("M392 292 q8 -10 14 0 t14 -2", 4, "#d98a80")}"""
save(__file__, ART)
