"""Red-legged seriema throwing its head back to yelp across the grassland."""
from _feather import *

DUN = fur("#b09a80")
BODY = [(106, 172, 13), (146, 164, 31), (196, 158, 38), (234, 134, 25)]
ART = f"""{ground(**SAVANNA)}{shank("lf", (200, 188), (226, 226), (218, 288), 16, far(DUN), "#c94a38", 1.15)}
{feathers(112, 172, 154, 176, 4, 92, 16, ("#5a4a3c", "#8a7660"))}{line("M22 190 l6 14 M34 208 l4 8", 7, "#f1e6d0")}
{shaded("body", tube(*BODY), *DUN, '<path d="M96 186 C140 200 190 200 240 168 V220 H96Z" fill="#efe6d6"/>')}
{shank("l", (172, 192), (194, 232), (182, 291), 19, DUN, "#e0604c", 1.15)}
{folded("w", 224, 146, -10, 136, 60, fur("#9a846a"), fur("#5a4a3c"), 5, 3, line("M-40 20 l-16 4 M-66 14 l-14 3", 4, "#efe6d6"))}
{shaded("neck", tube((224, 138, 24), (250, 106, 13), (258, 70, 12)), *DUN, line("M236 116 l4 8 M246 104 l4 8 M250 88 l5 7 M244 124 l5 8 M256 72 l4 7", 2.6, "#7a6650"))}
{at(264, 60, -48, line("M14 -12 C22 -26 22 -38 14 -48 M17 -10 C30 -22 34 -34 30 -46 M11 -13 C12 -26 8 -36 0 -44", 3, "#7a6650") + bill("b", 17, 0, 0, 34, 15, fur("#d9482e"), .4, gape=30) + shaded("head", "M-22 6 C-24 -14 -4 -20 12 -14 C24 -8 24 6 16 13 C2 20 -18 20 -22 6Z", *DUN, '<path d="M-2 -4 C6 -12 18 -8 22 0 C14 6 2 6 -2 -4Z" fill="#6fb0d0"/>') + look(8, -3, 4.6, "#f0d65a", "#4a3a2c"))}
<g fill="none" stroke="#b08a50" stroke-width="4" stroke-linecap="round"><path d="M322 30 q8 14 2 28 M340 20 q14 22 4 46 M358 10 q20 32 6 64"/></g>"""
save(__file__, ART)
