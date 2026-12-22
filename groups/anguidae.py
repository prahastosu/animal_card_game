"""Slow worm: a legless lizard with shiny bronze skin, blunt tail and a lizard's eyelids, in leaf litter."""
from _reptile import *

SKIN = ("#e3bd7c", "#bd8d4a", "#85602f")
BACK_ = [(24, 268, 5), (62, 232, 11), (112, 220, 14), (158, 244, 15), (204, 270, 15), (256, 262, 15), (282, 222, 15), (262, 186, 14), (226, 180, 13), (214, 152, 13), (238, 124, 13), (272, 116, 13)]
HEAD = "M-16 -8 C-8 -20 30 -18 44 -8 C52 -2 52 8 44 12 C28 18 4 18 -14 13Z"
litter = "".join(leaf(x, y, a, s, c, v) for x, y, a, s, c, v in ((18, 304, -14, .9, "#c9803a", "#8f5522"), (84, 314, 10, .8, "#d9a441", "#a5742a"), (150, 306, -8, 1, "#b5682f", "#7f451c"), (330, 298, -24, 1, "#d9a441", "#a5742a"), (376, 312, 8, .9, "#c9803a", "#8f5522"), (398, 292, 30, .8, "#b5682f", "#7f451c"), (250, 316, 4, .9, "#c9803a", "#8f5522")))
ART = f"""{ground(**{**FOREST, "tufts": ()})}{litter}
<g transform="translate(0 26)">{shaded("body", tube(*BACK_), *SKIN, stripe(BACK_, 0, 3, "#6b4a22") + stripe(BACK_, -.62, 5, "#8a6533") + stripe(BACK_, .45, 2.5, "#f3dcae"))}
{at(272, 116, 4, '<path d="M48 5 C60 5 66 1 72 -3 M60 4 C66 6 70 8 74 11" fill="none" stroke="#6b3340" stroke-width="2.600" stroke-linecap="round"/>' + shaded("head", HEAD, *SKIN, '<path d="M-20 4 C4 0 30 2 54 6 V24 H-20Z" fill="#8a6533"/>') + line("M46 7 C34 7 24 8 14 9", 2, "#4f3718") + look(24, -4, 4.6, "#c25a2c", "#4f3718") + '<ellipse cx="44" cy="-1" rx="1.500" ry="1.200" fill="#4f3718"/>', 1.2)}</g>"""
save(__file__, ART)
