"""Macrauchenia stretching up to browse: camel-like body, long neck, nostrils high on the face, three-toed feet."""
from _mammal import *

BODY = [(98, 158, 32), (146, 150, 46), (204, 152, 46), (250, 148, 38)]
NECK = [(238, 154, 34), (276, 116, 23), (304, 72, 17), (318, 50, 14)]
toes = lambda x, y, t: "".join(f'<path d="M{x + i * 8 - 11} {y - 5} h9 l2 11 h-12Z" fill="{t}"/>' for i in range(3))
leg = lambda n, j, w, t, c: shaded(n, tube(*[(*p, w * k) for p, k in zip(j, (1, .6, .4, .36))]), *t) + toes(j[-1][0] + 1, j[-1][1] + 4, c)
ART = f"""{ground()}<path d="M448 20 C420 24 404 34 392 50" fill="none" stroke="#766d59" stroke-width="7" stroke-linecap="round"/>{leaf(400, 42, 150, .9, "#a39982", "#766d59")}{leaf(412, 34, 60, 1, "#a39982", "#766d59")}{leaf(428, 24, 100, 1, "#a39982", "#766d59")}{leaf(392, 50, 90, .8, "#a39982", "#766d59")}
{tailed("tail", [(74, 148, 7), (56, 176, 5), (50, 208, 6)])}
{leg("hf", [(126, 172), (142, 220), (130, 250), (136, 284)], 22, STONE_FAR, DARK)}{leg("af", [(244, 172), (264, 222), (262, 254), (266, 284)], 19, STONE_FAR, DARK)}
{trunk("body", BODY)}
{shaded("neck", tube(*NECK), *STONE, f'<path d="M262 170 C296 140 318 100 336 60 L350 90 L290 190Z" fill="{CREAM}"/>')}
{leg("h", [(104, 166), (124, 222), (104, 252), (108, 288)], 31, STONE, INK)}{leg("a", [(226, 166), (238, 222), (232, 256), (234, 288)], 26, STONE, INK)}
{at(330, 44, -10, ear("e2", -12, -14, 10, 7, 20, tip=.6) + shaded("head", "M-26 -10 C-18 -26 4 -26 20 -16 C32 -10 50 -8 62 -2 C70 4 68 16 58 18 C40 20 22 18 6 18 C-12 22 -32 10 -26 -10Z", *STONE) + ear("e", -18, -12, -22, 7, 22, tip=.6) + '<ellipse cx="26" cy="-10" rx="5" ry="3" fill="#2f2a1e" transform="rotate(24 26 -10)"/>' + eye(7, -8, 4.200) + line("M64 10 C54 12 46 12 38 9", 2.400))}"""
save(__file__, ART)
