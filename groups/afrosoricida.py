"""Lowland streaked tenrec: black and yellow stripes, a crown of quills, digging for worms."""
from _mammal import *

BLACK = ("#5a4d48", "#362c29", "#1f1816")
BODY = [(98, 236, 26), (132, 214, 44), (184, 204, 52), (236, 208, 42), (268, 218, 29)]
HEAD = "M-28 -16 C-14 -32 10 -28 28 -14 C48 0 72 12 96 26 C98 34 88 36 78 34 C52 32 24 32 -2 26 C-26 20 -36 2 -28 -16Z"
quills = "".join(at(x, y, a - 46, f'<path d="M-4 -2.600 L{24 + (i % 3) * 6} 0 L-4 2.600Z" fill="{("#f2cf4a", "#362c29", "#fbe9a6")[i % 3]}"/>') for i, (x, y, a) in enumerate(back(BODY, 1, 44, 1)))
crown = "".join(at(-14 + i * 1.500, -20 + i * .5, -170 + i * 10, f'<path d="M0 -2.800 L{36 - i % 2 * 8} 0 L0 2.800Z" fill="{("#f2cf4a", "#fbe9a6")[i % 2]}"/>') for i in range(12))
WORM = [(352, 296, 4), (366, 282, 4.500), (382, 288, 4.500), (396, 278, 4), (408, 286, 3)]
ART = f"""{ground(**FOREST)}{leaf(26, 312, 8, .8, "#c9803a", "#8f5522")}{shaded("worm", tube(*WORM), *fur("#d98a86"))}
{quills}{paw("hf", [(150, 236), (172, 262), (166, 288)], 13, far(BLACK), claws="#d9c3a0")}{paw("af", [(256, 230), (280, 256), (288, 286)], 13, far(BLACK), claws="#d9c3a0")}
{shaded("body", tube(*BODY), *BLACK, stripe(BODY, .62, 11, "#f2cf4a") + stripe(BODY, .08, 13, "#f2cf4a") + stripe(BODY, -.62, 14, "#f6e3b0"))}
{paw("h", [(128, 238), (154, 266), (134, 290)], 18, BLACK, claws="#d9c3a0")}{paw("a", [(236, 234), (264, 264), (256, 290)], 17, BLACK, claws="#d9c3a0")}
{at(290, 214, 12, crown + shaded("head", HEAD, *BLACK, '<path d="M-14 -24 C10 -20 40 -2 96 24 L92 32 C56 18 20 2 -20 -6Z" fill="#f2cf4a"/><path d="M-30 14 C6 16 40 24 84 32 V40 H-30Z" fill="#f6e3b0"/>') + ear("e", -12, -8, -30, 9, 15, BLACK, "#c98f7e") + look(28, 6, 4.400, "#17110f", "#17110f") + nose(93, 28, 5, "#d98a86") + whiskers(74, 28, 24, "#4a3a34"), 1.06)}"""
save(__file__, ART)
