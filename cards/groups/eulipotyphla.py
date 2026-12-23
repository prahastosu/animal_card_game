"""European hedgehog sniffing out a snail: brown spines with pale tips, pointed face, short legs."""
from math import cos, radians, sin

from _mammal import *

FACE = fur("#c79a6c")
D = "M96 262 C82 200 130 136 206 130 C262 128 300 158 312 206 C316 226 308 246 292 256 C240 276 140 280 96 262Z"
spines = "".join(at(x, y, a, f'<path d="M-10 -5 L22 0 L-10 5Z" fill="{("#6b4a30", "#59402c")[i % 2]}"/><path d="M8 -2 L22 0 L8 2Z" fill="#f0dcb4"/>')
                 for i, (x, y, a) in enumerate([(206 + r * 1.15 * cx - 6, 226 + r * cy, ang) for r in (100, 84, 67, 50, 33, 16) for ang in range(188 + r % 7, 340, 9 if r > 60 else 14) for cx, cy in [(cos(radians(ang)), sin(radians(ang)))]]))
SNAIL = '<path d="M-26 0 C-14 -8 20 -8 30 -6 C36 -8 38 -16 42 -18 C48 -14 46 -2 38 0Z" fill="#d9b27e"/><path d="M40 -16 L44 -28 M43 -15 L51 -25" stroke="#d9b27e" stroke-width="2.500" stroke-linecap="round"/><circle cx="6" cy="-17" r="17" fill="#c9803a"/><path d="M6 -17 m-3 0 a3.500 3.500 0 1 1 5 4 a8 8 0 1 1 -12 -8 a12 12 0 0 1 20 6" fill="none" stroke="#8f5522" stroke-width="3" stroke-linecap="round"/>'
ART = f"""{ground(**MEADOW)}{leaf(40, 306, -12, .9, "#d9a441", "#a5742a")}{at(394, 299, 0, SNAIL, .85)}
{paw("hf", [(168, 254), (182, 272), (178, 289)], 13, far(FACE), claws="#5d4028")}{paw("af", [(288, 250), (302, 270), (304, 287)], 12, far(FACE), claws="#5d4028")}
<path d="M110 250 C160 236 260 236 312 236 C304 268 270 278 210 278 C150 278 116 272 110 250Z" fill="#c79a6c"/><path d="M112 258 C150 270 270 270 308 250 C300 270 270 278 210 278 C150 278 118 272 112 258Z" fill="#94703f"/>
{shaded("spiny", D, "#7a5638", "#59402c", "#3d2b1e")}{spines}
{paw("h", [(136, 262), (156, 276), (144, 292)], 16, FACE, claws="#5d4028")}{paw("a", [(262, 260), (282, 276), (274, 292)], 15, FACE, claws="#5d4028")}
{at(306, 222, 8, shaded("head", "M-24 -26 C-8 -38 14 -32 30 -16 C46 -4 66 4 80 12 C82 22 70 26 58 26 C36 32 4 38 -16 30 C-34 20 -36 -14 -24 -26Z", *FACE, '<path d="M4 -24 C18 -28 34 -14 46 -2 C36 10 16 10 6 0Z" fill="#8a6240"/>') + ear("e", -8, -18, -10, 13, 19, FACE, "#8a6240") + look(27, -8, 5.600, "#17100c", "#17100c") + nose(79, 11, 7, "#201713") + line("M68 21 Q56 27 46 22", 2.400, "#6b4a2e") + "".join(at(-20 + i * 3, -30 + i * 1.400, -140 + i * 13, f'<path d="M-6 -4 L20 0 L-6 4Z" fill="{("#6b4a30", "#f0dcb4")[i % 2]}"/>') for i in range(8)), 1.05)}"""
save(__file__, ART)
