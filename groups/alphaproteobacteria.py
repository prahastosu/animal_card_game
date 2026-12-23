"""Rhizobium: bacteria housed in clover root nodules, turning air into fertiliser."""
from _germ import *

nod = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#f0c0a8" stroke="#b8785c" stroke-width="4"/><circle cx="{x - r * .3:.0f}" cy="{y - r * .3:.0f}" r="{r * .25:.0f}" fill="#fbe3d6"/>'
clover = lambda x, y, s: at(x, y, 0, "".join(at(0, 0, a, '<path d="M0 0 C-26 -8 -30 -38 -14 -44 C-6 -46 0 -40 0 -36 C0 -40 6 -46 14 -44 C30 -38 26 -8 0 0Z" fill="#5f9c45"/><path d="M-13 -20 L0 -27 L13 -20" fill="none" stroke="#a8d67c" stroke-width="4"/>') for a in (0, 120, 240)), s)
inner = "".join(rod([(x, y, 14), (x + 32 * cos(a), y + 32 * sin(a), 14)], "#d9708c", .45) for x, y, a in ((276, 176, .3), (340, 162, 1.1), (262, 236, -.5), (322, 222, .2), (372, 226, -.9), (296, 288, .1), (356, 280, .5), (404, 174, .9)))
top = "M0 104 C100 94 200 108 300 98 C360 94 410 100 448 102"
ART = f"""<rect width="448" height="333" fill="#d9ecf3"/>{line("M112 104 C110 80 90 70 78 56 M112 104 V44 M112 104 C120 84 140 76 152 62", 6, "#6fae4c")}{clover(76, 54, .8)}{clover(154, 60, .8)}{clover(112, 36, .9)}<path d="{top} V333 H0Z" fill="#7a5a40"/><path d="{top} V116 C410 114 360 108 300 112 C200 122 100 108 0 118Z" fill="#6f9c45"/>{line("M112 108 C116 170 100 230 114 340 M112 150 C80 170 50 180 26 220 M110 196 C150 210 170 230 186 270 M108 246 C80 260 60 280 50 320", 10, "#e6cfa8")}{nod(66, 176, 17)}{nod(36, 206, 13)}{nod(152, 212, 17)}{nod(102, 226, 15)}{nod(72, 268, 16)}{nod(122, 284, 14)}{nod(178, 252, 13)}<path d="M160 200 L246 150 M160 224 L236 282" stroke="#fff" stroke-width="5"/>{lens(328, 220, 96, "z", inner, "#fbe3dc")}"""
save(__file__, ART)
