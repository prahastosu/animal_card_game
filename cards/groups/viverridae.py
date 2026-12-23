"""Genet slinking down a branch at night: spots in rows, ringed tail, pale face marks."""
from _mammal import *

FUR = fur("#c9b283")
INKY = "#33271f"
BODY = [(150, 126, 20), (184, 122, 28), (230, 140, 29), (270, 160, 25), (296, 168, 19)]
TAIL = [(148, 122, 11), (112, 104, 12), (72, 108, 12), (36, 136, 11), (22, 176, 6)]
B = "M0 126 C100 150 200 186 300 226 C360 250 410 262 448 268 V296 C390 290 340 276 290 258 C190 220 90 178 0 156Z"
ART = f"""<circle cx="372" cy="62" r="32" fill="#fdf3d0"/><circle cx="362" cy="56" r="6" fill="#ecdcab"/><circle cx="382" cy="70" r="8" fill="#ecdcab"/>
{shaded("br", B, "#a5814f", "#86643c", "#5f4526", line("M30 146 q80 22 140 50 M230 214 q70 30 150 48", 3, "#6f4f31"))}{leaf(60, 166, 80, 1.1)}{leaf(390, 260, -60, 1.1)}{leaf(418, 266, -20, .9)}{leaf(150, 208, 100, 1)}
{tailed("tail", TAIL, FUR, rings(TAIL, 7, 4, INKY, 2))}
{paw("hf", [(184, 138), (212, 158), (206, 178)], 14, far(FUR), claws=INKY, rot=22)}{paw("af", [(288, 176), (322, 196), (346, 232)], 12, far(FUR), claws=INKY, rot=22)}
{trunk("body", BODY, FUR, "#efe3c8", stripe(BODY, .82, 6, INKY) + dots(BODY, 4, 4, INKY, .42, 1, None, 1.500) + dots(BODY, 4, 3.600, INKY, .0, 3, None, 1.400) + dots(BODY, 4, 3, INKY, -.4, 5, None, 1.300))}
{paw("h", [(162, 134), (192, 164), (166, 184)], 23, FUR, spots([(160, 130, 3), (174, 142, 3), (182, 156, 3), (166, 148, 3)], INKY), end=fur("#6b5642"), claws=INKY, rot=22)}{paw("a", [(264, 172), (284, 204), (280, 226)], 17, FUR, spots([(262, 170, 3), (272, 184, 3)], INKY), end=fur("#6b5642"), claws=INKY, rot=20)}
{at(322, 156, 12, ear("e2", 2, -24, 14, 10, 24, far(FUR), "#d9a090", .4) + shaded("head", "M-26 -12 C-20 -32 4 -34 20 -24 C34 -16 48 -8 56 0 C58 8 48 14 38 14 C20 22 -8 22 -20 12 C-28 4 -30 -4 -26 -12Z", *FUR, '<path d="M30 -8 C40 -6 44 4 42 12 H32 C35 4 34 -2 30 -8Z" fill="#33271f"/><path d="M38 0 L64 4 V24 H36Z" fill="#fdf3e2"/>') + ear("e", -12, -20, -18, 11, 26, FUR, "#e6b0a0", .4) + '<path d="M10 -2 C16 2 24 2 28 -2 L22 6Z" fill="#fdf3e2"/>' + look(18, -9, 5.400, "#e0a030", INKY, True) + nose(54, -1, 4.600, "#4a2e26") + line("M50 8 C44 12 36 12 30 9", 2, INKY) + whiskers(42, 4, 26, "#fff6e8"), 1.08)}"""
save(__file__, ART)
