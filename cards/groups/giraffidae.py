"""Giraffe drinking: front legs splayed wide so that long neck can reach the water."""
from _mammal import *

FUR = fur("#f0d29a")
PATCH = "#b0662c"
BODY = [(84, 112, 28), (120, 104, 40), (170, 106, 46), (218, 116, 42)]
NECK = [(204, 116, 38), (258, 142, 27), (308, 184, 20), (344, 228, 16)]


def patches(points, step, rows, k=1.0, start=1):
    out = ""
    for i, (x, y, w, nx, ny) in enumerate(smooth(points)[start::step]):
        for off in rows[i % 2]:
            out += at(round(x + nx * w * off, 1), round(y + ny * w * off, 1), (i * 47 + off * 60) % 360 // 1, f'<path d="M-9 -7 L2 -10 L10 -3 L8 7 L-3 10 L-11 3Z" fill="{PATCH}" stroke="{PATCH}" stroke-width="2" stroke-linejoin="round"/>', round(k * (w + 12) / 58, 2))
    return out


leg = lambda n, j, w, t: hoof(n, j, w, t, patches([(*p, w * (1 - .5 * i / 3)) for i, p in enumerate(j)][:3], 4, ((.4, -.6), (-.1,)), 1.0, 2), "#5a4030")
ART = f"""{ground(**{**SAVANNA, "tufts": ((22, 30, -7), (36, 42, 4), (50, 26, 9))})}<path d="M326 294 C350 284 400 286 448 288 V333 H336 C318 318 316 304 326 294Z" fill="#7fb8c4"/>{line("M356 312 h44 M384 322 h40", 3, "#b9dde3")}
{tailed("tail", [(62, 106, 6), (46, 140, 4), (44, 172, 3)], FUR)}<path d="M44 164 C34 180 34 196 40 210 C50 200 54 180 47 164Z" fill="#3a261a"/>
{leg("hf", [(108, 128), (124, 190), (112, 238), (120, 284)], 19, far(FUR))}{leg("af", [(222, 138), (264, 186), (288, 236), (308, 284)], 18, far(FUR))}
{shaded("body", tube(*BODY), *FUR, patches(BODY, 5, ((.72, 0, -.7), (.36, -.36)), 1.0))}
{line("M" + " L".join(f"{x + 1:.0f} {y - 3:.0f}" for x, y, a in back(NECK, 7, None, 2)), 7, "#8a4a20")}{shaded("neck", tube(*NECK), *FUR, patches(NECK, 5, ((.5, -.5), (0,)), 1.0, 5))}
{leg("h", [(88, 122), (110, 192), (90, 240), (96, 288)], 29, FUR)}{leg("a", [(200, 136), (186, 194), (164, 242), (150, 288)], 24, FUR)}
{at(360, 238, 48, "".join(line(f"M{x} -16 L{x - 4} -36", 5, "#c99a5a") + f'<circle cx="{x - 4}" cy="-38" r="5" fill="#3a261a"/>' for x in (2, -10)) + shaded("head", "M-26 -6 C-24 -24 -2 -26 12 -18 C28 -12 46 -8 56 0 C64 8 60 18 48 18 C30 20 12 20 -4 20 C-22 20 -30 6 -26 -6Z", *FUR, f'<path d="M36 -16 C34 0 36 10 40 26 H76 V-16Z" fill="#d9b88a"/>' + spots([(-14, 0, 5), (-4, 12, 4), (20, 8, 4)], PATCH)) + ear("e", -20, -10, -52, 6, 22, FUR, "#e8b59c", .7) + look(8, -7, 4.600, "#2a1810", "#5a3a22") + '<ellipse cx="54" cy="4" rx="3" ry="2" fill="#4a3022"/>' + line("M56 13 C48 15 42 14 34 11", 2, "#7a5230"), .98)}"""
save(__file__, ART)
