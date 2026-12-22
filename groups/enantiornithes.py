"""Iberomesornis in flight after a beetle: sparrow-sized, tiny teeth, short tail, speckled breast."""
from _bird import *

BODY = [(112, 216, 6), (150, 204, 20), (198, 186, 36), (246, 164, 32), (280, 144, 22)]
HEAD = "M-26 -10 C-22 -36 8 -44 30 -30 C42 -22 52 -14 70 -8 C76 -4 76 3 70 5 C52 10 38 18 20 24 C-8 28 -30 14 -26 -10Z"
BUG = '<g fill="#d6cdb9" stroke="#857b67" stroke-width="1.400"><ellipse cx="-6" cy="-13" rx="5" ry="13" transform="rotate(-24)"/><ellipse cx="8" cy="-13" rx="5" ry="13" transform="rotate(22)"/></g><ellipse rx="13" ry="8" fill="#5f5747"/><circle cx="14" cy="1" r="5" fill="#4a4336"/><path d="M17 -3 q6 -6 11 -5 M18 0 q7 -2 11 1" stroke="#4a4336" stroke-width="1.600" fill="none"/>'
ART = f"""<g transform="translate(12 30) scale(.94)">{wing("wf", [(236, 150, 10), (256, 106, 8), (302, 72, 5), (330, 34, 3)], (40, -40), (52, 58), 14, 13, FAR_FEATHERS, FAR_FEATHERS, STONE_FAR)}
{feathers(122, 212, 146, 190, 7, 74, 13)}
<path d="{tube((186, 214, 9), (176, 236, 5), (154, 242, 3.5))}" fill="{STONE[2]}"/>{claw(154, 242, 160, 13, 3)}{claw(154, 243, 130, 13, 3)}<path d="{tube((206, 212, 9), (202, 238, 5), (182, 250, 3.5))}" fill="{STONE[2]}"/>{claw(182, 250, 160, 13, 3)}{claw(182, 251, 128, 13, 3)}
{shaded("body", fuzz(BODY, 4), *STONE, f'<path d="{tube((130, 232, 8), (184, 220, 20), (240, 200, 24), (290, 172, 14))}" fill="{CREAM}"/>' + spots([(196, 206, 3), (212, 200, 3), (228, 198, 3), (244, 190, 3), (260, 182, 3), (206, 214, 3), (224, 210, 3), (242, 204, 3), (258, 194, 3)]))}
{at(290, 132, -6, shaded("head", HEAD, *STONE, '<path d="M-34 -20 C-10 -50 30 -40 48 -14 C28 -22 0 -20 -30 -2Z" fill="#776c57"/>') + teeth(68, 3, 42, 9, 7, 4) + line("M71 3 C58 6 46 9 34 12", 2.2) + eye(20, -9, 7, False) + '<ellipse cx="58" cy="-6" rx="2" ry="1.300" fill="#2f2a1e"/>')}
{wing("w", [(222, 164, 15), (196, 112, 11), (134, 86, 7), (92, 40, 3)], (140, 212), (76, 78), 16, 15)}
{at(406, 104, -20, BUG, 1.1)}</g>"""
save(__file__, ART)
