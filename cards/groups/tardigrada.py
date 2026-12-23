"""Water bear plodding over moss on eight stubby legs, built to outlast ice, boiling and open space."""
from _soft import *

TAN = fur("#d9a86c")


def paw(n, x, y, r, tones):
    return at(x, y, r, line("M-13 44 l-9 13 M-4 48 l-4 15 M5 48 l3 15 M14 44 l9 12", 4, "#6b4a28") + shaded(n, "M-26 -14 C-28 14 -24 36 -16 48 C-6 54 8 54 16 48 C24 36 28 14 26 -14Z", *tones))


BODY = "M54 190 C40 140 76 92 136 86 C200 70 270 74 316 98 C346 98 380 112 390 144 C396 158 392 176 378 184 C360 196 336 204 312 214 C250 240 150 238 96 222 C76 216 60 206 54 190Z"
folds = line("M120 80 C106 120 108 180 126 236 M184 72 C172 120 174 190 188 240 M250 72 C242 120 244 180 254 236 M312 92 C304 130 306 180 314 216", 6, "#a87a44")
ART = f"""{water("#cfe6ea", "#bfdce0")}<path d="M-10 268 C100 244 330 276 458 250 V343 H-10Z" fill="#6f9c45"/>{"".join(leaf(x, y, r, 1.1, c, "#4f7a30") for x, y, r, c in ((20, 290, -70, "#8fb85c"), (70, 300, -110, "#7fae4c"), (150, 304, -80, "#8fb85c"), (240, 306, -100, "#7fae4c"), (320, 302, -72, "#8fb85c"), (400, 294, -110, "#7fae4c"), (440, 290, -80, "#8fb85c")))}
{paw("f1", 156, 214, 8, far(TAN))}{paw("f2", 226, 218, -6, far(TAN))}{paw("f3", 292, 206, -14, far(TAN))}{paw("n4", 82, 204, 34, TAN)}{shaded("body", BODY, *TAN, folds)}{paw("n1", 124, 222, 14, fur("#e0b47c"))}{paw("n2", 196, 228, 0, fur("#e0b47c"))}{paw("n3", 266, 222, -10, fur("#e0b47c"))}
{at(390, 156, 10, '<ellipse rx="12" ry="17" fill="#e8c492"/><ellipse cx="4" rx="6" ry="10" fill="#7a4f28"/>')}<circle cx="352" cy="132" r="7" fill="#2a1a10"/><circle cx="350" cy="130" r="2.200" fill="#fff"/>{shine("M84 140 C96 118 114 106 134 102", 9, .35)}{line("M364 168 q8 6 14 2", 3, "#a87a44")}{bubbles(60, 60, "#ffffff")}"""
save(__file__, ART)
