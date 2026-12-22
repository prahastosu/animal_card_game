"""Pachycephalosaurus charging: forehead swells into one thick bald dome, small knobs round the back of the skull."""
from _dinosaur import *

BODY = [(10, 118, 3), (58, 122, 10), (112, 130, 20), (164, 142, 34), (212, 150, 36), (252, 150, 27), (284, 146, 20), (304, 142, 18)]
# One outline: the dome is the forehead itself, running straight down into the snout.
HEAD = "M-24 8 C-32 -6 -28 -26 -14 -38 C4 -54 32 -52 45 -34 C52 -24 60 -15 70 -8 C80 -2 88 6 89 14 C90 22 84 27 74 26 C54 26 34 30 12 30 C-8 30 -20 22 -24 8Z"
knobs = "".join(shaded(f"k{i}", f"M{x - r} {y} A{r} {r} 0 1 1 {x + r} {y} A{r} {r} 0 1 1 {x - r} {y}Z", *HORN) for i, (x, y, r) in enumerate(((-27, -12, 5), (-28, -1, 5.5), (-24, 10, 5), (-15, 19, 4.5))))
small = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#776c57"/>' for x, y, r in ((-14, -8, 3), (-4, -12, 3), (7, -14, 2.8), (20, -13, 2.6), (32, -11, 2.4)))
dust = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .6}"/>' for x, y, r in ((52, 294, 15), (76, 286, 10), (32, 284, 9), (98, 296, 11)))
ART = f"""{ground()}<g fill="#d5cfc3">{dust}</g>
{leg("hf", (190, 158), (188, 210), (132, 224), (96, 256), 25, far=True, rot=60)}{arm("af", (262, 174), (272, 198), (294, 204), 7, 3, rot=30, reach=7, nail=6, far=True)}
{body("body", BODY, '<path d="M0 100 H180 L300 110 L320 140 C290 146 262 146 236 146 C200 140 160 136 120 134 C70 130 30 126 0 122Z" fill="#776c57"/>')}
{leg("h", (178, 150), (228, 190), (208, 238), (256, 287), 31)}{arm("a", (250, 172), (254, 202), (278, 212), 9, 3, rot=40, reach=7, nail=7)}
{at(322, 138, 22, shaded("head", HEAD, *STONE, '<path d="M-14 -24 C-4 -40 18 -46 32 -34 C36 -28 28 -28 18 -30 C6 -32 -2 -26 -8 -19 C-12 -16 -17 -18 -14 -24Z" fill="#c2b9a4"/><path d="M76 -4 C78 8 78 18 74 34 H104 V-4Z" fill="#5f5747"/>') + small + knobs + line("M75 21 C58 20 44 22 32 23") + eye(32, 0, 6), 1.08)}"""
save(__file__, ART)
