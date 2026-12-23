"""Brown bear standing up to sniff the air."""
from _mammal import *

FUR = fur("#8a5630")
SNOUT = "#c79a68"
CL = "#e9dcc4"
ART = f"""{ground(**MEADOW)}
{shaded("l2", tube((252, 208, 34), (270, 246, 24), (264, 276, 18)), *far(FUR))}{at(266, 297, 0, shaded("p2", "M-24 0 C-26 -20 4 -24 26 -18 C44 -14 48 -4 44 0Z", *far(FUR)) + "".join(claw(34 + i * 4, -9 + i * 3, 20, 11, 2.600, CL) for i in range(3)))}
{shaded("a2", tube((266, 124, 22), (308, 162, 16), (322, 198, 12)), *far(FUR))}{"".join(claw(316 + i * 6, 206, 82 - i * 8, 13, 2.600, CL) for i in range(3))}
{shaded("body", tube((208, 208, 45), (212, 176, 53), (226, 136, 48), (242, 100, 36)), *FUR, '<path d="M262 90 C288 130 286 200 248 262 H320 V90Z" fill="#a87246"/>')}
{shaded("l1", tube((198, 212, 41), (212, 250, 28), (200, 276, 20)), *FUR)}{at(198, 299, 0, shaded("p1", "M-28 0 C-30 -22 4 -26 30 -20 C50 -16 54 -4 50 0Z", *FUR) + "".join(claw(38 + i * 5, -10 + i * 3, 20, 13, 3, CL) for i in range(3)))}
{shaded("a1", tube((214, 130, 30), (244, 178, 20), (286, 188, 15)), *FUR)}{"".join(claw(292 + i * 4, 199 - i * 7, 50 - i * 14, 15, 3, CL) for i in range(3))}
{at(260, 68, -8, ear("e2", 12, -40, 16, 13, 20, far(FUR), SNOUT) + shaded("head", "M-42 -12 C-38 -44 0 -52 26 -40 C40 -32 48 -22 64 -18 C78 -14 80 4 70 12 C54 20 36 22 18 28 C-8 36 -34 30 -42 14 C-46 4 -44 -4 -42 -12Z", *FUR, f'<path d="M36 -28 C44 -14 42 10 30 30 H90 V-30Z" fill="{SNOUT}"/>') + ear("e", -20, -36, -16, 15, 22, FUR, SNOUT) + look(21, -18, 4.800, "#5a3418", "#24160d") + nose(70, -11, 8, "#1f1613") + line("M68 8 C56 14 44 14 34 10", 2.600, "#4a2c18"), 1.08)}"""
save(__file__, ART)
