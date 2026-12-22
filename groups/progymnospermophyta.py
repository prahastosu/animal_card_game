"""Archaeopteris, the first true tree: a conifer's trunk under a fern's fronds, shading the first forests."""
from _plant import *

c1, c2, c3 = "#766d59", "#8c826c", "#a39982"
bough_ = lambda x, y, dx, dy, c, s=30: feather_leaf([(x, y), (x + dx * .5, y + dy * .5 - 12), (x + dx, y + dy)], s, 14, c, 2, 58, 5, stem="#5f5747", kind="spoon")
T = [(224, 290, 25), (222, 230, 17), (226, 140, 12), (224, 40, 5)]
small = lambda x, y, s: at(x, y, 0, line("M0 0 V-120", 9, "#b7ad9b") + "".join(f'<ellipse cy="{-40 - i * 26}" rx="{52 - i * 12}" ry="17" fill="#b7ad9b"/>' for i in range(4)), s)
ART = f"""{outdoors("#e6e2da", "#d0cabd", "#b7ad9b", "#a39982")}{small(56, 288, 1)}{small(396, 288, 1.1)}{small(120, 284, .7)}{shaded("trunk", tube(*T), *STONE)}{bough_(224, 190, -140, 44, c1)}{bough_(224, 190, 140, 44, c1)}{bough_(224, 150, -128, 14, c2)}{bough_(224, 150, 128, 14, c2)}{bough_(224, 110, -104, -8, c3)}{bough_(224, 110, 104, -8, c3)}{bough_(224, 76, -70, -26, c2, 25)}{bough_(224, 76, 70, -26, c2, 25)}{bough_(224, 54, -34, -36, c3, 20)}{bough_(224, 54, 34, -36, c3, 20)}<path d="M170 312 C190 296 206 298 224 300 C244 298 260 298 280 314Z" fill="#766d59"/>"""
save(__file__, ART)
