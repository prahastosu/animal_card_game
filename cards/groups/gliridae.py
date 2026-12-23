"""Hazel dormouse asleep for the winter: a golden ball in a leaf nest, tail wrapped over its nose."""
from _mammal import *

FUR = fur("#e0a04c")
CREAMY = "#fbe8c4"
nest = "".join(leaf(224 + 142 * c, 236 + 58 * s, a, sz, f, v) for c, s, a, sz, f, v in (
    (-1, -.1, 200, 1.1, "#c9803a", "#8f5522"), (-.95, .35, 170, 1.2, "#b5682f", "#7f451c"), (-.75, .75, 150, 1.1, "#d9a441", "#a5742a"), (.7, .8, 30, 1.1, "#c9803a", "#8f5522"),
    (.95, .4, 10, 1.2, "#d9a441", "#a5742a"), (1, -.1, -20, 1.1, "#b5682f", "#7f451c"), (-.9, -.5, 220, 1, "#d9a441", "#a5742a"), (.9, -.5, -40, 1, "#c9803a", "#8f5522")))
front = "".join(leaf(x, y, a, s, f, v) for x, y, a, s, f, v in ((96, 268, 20, 1.4, "#d9a441", "#a5742a"), (150, 296, -8, 1.4, "#b5682f", "#7f451c"), (210, 300, 6, 1.4, "#c9803a", "#8f5522"), (276, 300, -14, 1.4, "#d9a441", "#a5742a"), (314, 278, -34, 1.2, "#b5682f", "#7f451c")))
TAIL = [(118, 250, 12), (160, 278, 17), (222, 286, 19), (282, 270, 19), (318, 230, 17), (326, 190, 13)]
ART = f"""{ground(**FOREST)}{nest}
{shaded("body", "M108 214 C106 146 160 104 226 106 C296 108 342 158 340 218 C336 276 286 300 222 298 C156 298 110 272 108 214Z", *FUR, line("M168 150 C146 172 142 206 154 232", 3, "#bd7f33"))}
{at(256, 196, 24, ear("e2", 20, -42, 26, 14, 22, FUR, "#f0c0a0") + shaded("head", "M-44 -10 C-42 -42 -10 -54 20 -48 C48 -42 66 -18 74 4 C76 18 62 26 46 30 C20 42 -14 42 -32 26 C-44 14 -46 2 -44 -10Z", *FUR, f'<path d="M10 14 C30 0 58 -4 80 6 V46 H-6Z" fill="{CREAMY}"/>') + ear("e", -16, -40, -22, 16, 26, FUR, "#f4cdb0") + line("M12 -10 Q22 0 34 -8", 3.500, "#4a2c14") + nose(72, 4, 6, "#e08a80") + line("M66 14 Q56 22 46 18", 2.200, "#a56a2c") + whiskers(56, 8, 34, "#6b4420"))}
{hand(226, 250, -20, .7, fur("#f0b9a0"))}{hand(252, 258, -30, .7, fur("#f0b9a0"))}
{tailed("tail", TAIL, fur("#d08f3e"))}{front}
<g fill="none" stroke="#c98aa0" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path d="M330 104 h16 l-16 20 h16"/><path d="M364 66 h22 l-22 27 h22"/></g>"""
save(__file__, ART)
