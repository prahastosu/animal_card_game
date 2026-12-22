"""Springtail in mid-flip, launched by the fork folded under its belly."""
from _bug import *

VIO = fur("#7a6ac0")
P = [(150, 172, 20), (190, 152, 36), (236, 140, 38), (274, 138, 28)]
ART = f"""{ground(**FOREST)}{line("M120 286 C150 220 150 210 160 200", 4, "#b9c0dc")}<path d="M60 296 C62 270 78 268 84 290 M330 296 C336 262 356 264 360 290" stroke="#6d9a45" stroke-width="7" fill="none" stroke-linecap="round"/>{at(376, 296, 0, '<path d="M-6 6 V-30 H6 V6Z" fill="#f3e6cc"/><path d="M-32 -26 C-28 -58 28 -58 32 -26Z" fill="#e07a4c"/>')}
<g transform="rotate(-16 220 150)">{legs([[(216, 168), (232, 200), (224, 222)], [(238, 166), (260, 194), (256, 216)], [(258, 158), (290, 180), (292, 202)]], 9, far(VIO))}{line("M158 184 L150 216 L128 246 M150 216 L142 250", 8, "#5f4fa8")}
{shaded("body", tube(*P), *VIO, rings(P, 6, 2, "#f0c05c", 3, 26) + shine("M176 130 q34 -18 70 -16", 7, .35))}{legs([[(206, 176), (214, 208), (200, 230)], [(232, 174), (250, 204), (242, 228)], [(258, 164), (280, 194), (278, 216)]], 10, VIO)}
{oval("head", 304, 134, 30, 27, VIO, shine("M-14 -12 q8 -7 18 -6", 5, .4))}{line("M322 116 L346 92 L356 62 M314 110 L330 80 L328 50", 7, "#f0c05c")}{facet(316, 130, 6, 7, "#17131c")}{line("M320 146 q-6 6 -14 4", 3, "#4f4390")}</g>"""
save(__file__, ART)
