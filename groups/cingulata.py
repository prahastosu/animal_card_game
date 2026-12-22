"""Nine-banded armadillo: bony shell with folding bands in the middle, scaly tail, long ears."""
from _mammal import *

SHELL = fur("#a4937f")
SKIN = fur("#d9a58f")
D = "M84 238 C82 176 122 138 188 136 C250 134 292 164 298 226 C296 240 288 244 276 242 C220 250 150 252 104 250 C92 250 86 246 84 238Z"
bands_ = line(" ".join(f"M{x} 130 Q{x - 16 + i * 2} 190 {x - 4 + i * 2} 256" for i, x in enumerate(range(148, 240, 11))), 3, "#6f604f")
scales = "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="#7f705d"/>' for x, y in [(100 + i % 5 * 11 + (i // 5 % 2) * 5, 160 + i // 5 * 11) for i in range(40)] + [(246 + i % 5 * 11 + (i // 5 % 2) * 5, 160 + i // 5 * 11) for i in range(40)] if 90 < x < 134 or 246 < x < 296)
TAIL = [(96, 232, 13), (62, 250, 9), (32, 262, 6), (6, 260, 2)]
HEAD = "M-22 -14 C-10 -28 10 -26 26 -14 C44 -2 64 8 80 18 C82 26 74 28 64 26 C42 24 20 26 0 22 C-20 18 -30 0 -22 -14Z"
ART = f"""{ground(**MEADOW)}
{tailed("tail", TAIL, SHELL, rings(TAIL, 3, 1, "#6f604f"))}
{paw("hf", [(158, 240), (178, 262), (172, 287)], 14, far(SKIN), claws="#7a6552")}{paw("af", [(276, 236), (294, 258), (300, 285)], 13, far(SKIN), claws="#7a6552")}
<path d="M100 236 H290 C286 258 250 264 196 264 C140 264 104 258 100 236Z" fill="#d9a58f"/>
{paw("h", [(124, 240), (148, 264), (130, 290)], 19, SKIN, claws="#7a6552")}{paw("a", [(250, 240), (276, 264), (266, 290)], 17, SKIN, claws="#7a6552")}
{at(306, 210, 14, ear("e2", 2, -18, 10, 9, 32, SKIN, "#e7bcaa", .3) + shaded("head", HEAD, *SHELL, '<path d="M-26 6 C10 8 44 14 82 22 V34 H-26Z" fill="#d9a58f"/>') + ear("e", -10, -16, -14, 10, 35, SKIN, "#edc8b8", .3) + look(28, -4, 4.400, "#231812", "#5a4636") + nose(78, 19, 5, "#6e4438") + line("M72 25 C60 23 48 22 36 22", 1.800, "#8a5a48"), 1.05)}
{shaded("shell", D, *SHELL, scales + bands_ + line("M84 244 C140 256 240 252 298 234", 5, "#c9b9a2"))}"""
save(__file__, ART)
