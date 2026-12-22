"""Williamsonia: cycad-like fronds around big flower-like cones, opened for beetles before true flowers existed."""
from _plant import *

fr = "".join(feather_leaf([(x, y), (x + dx * .5, y + dy * .6 - 16), (x + dx, y + dy)], 32, 10, c, 2, 64, 6, stem="#5f5747", kind="strap") for x, y, dx, dy, c in ((224, 176, -190, 40, "#766d59"), (224, 176, 190, 40, "#766d59"), (224, 176, -178, -50, "#8c826c"), (224, 176, 178, -50, "#8c826c"), (224, 176, -112, -124, "#a39982"), (224, 176, 112, -124, "#a39982")))
bloom = lambda x, y, s: at(x, y, 0, petals(0, 0, 11, 74, 15, "#c2b9a4", 0, "point", .92, edge="#8c826c") + petals(0, 0, 11, 54, 13, "#d9d2c3", 16, "point", .92, edge="#a39982") + '<circle r="23" fill="#766d59"/>' + spots([(12 * cos(i * .9), 12 * sin(i * .9), 3.4) for i in range(7)] + [(0, 0, 3.6)], "#d9d2c3"), s)
T = [(224, 330, 54), (224, 270, 60), (224, 210, 46)]
beetle = at(330, 96, 50, line("M-9 -5 l-9 -6 M-10 3 h-10 M-8 10 l-8 7 M9 -5 l9 -6 M10 3 h10 M8 10 l8 7", 2.6, "#4a4030") + '<ellipse cy="4" rx="11" ry="15" fill="#5f5747"/><circle cy="-12" r="7" fill="#4a4030"/>' + line("M0 -6 V18", 2, "#a39982"))
ART = f"""{outdoors("#e6e2da", "#d0cabd", "#b7ad9b", "#a39982")}{fr}{shaded("trunk", tube(*T), *STONE, "".join(f'<path d="M{x - 11} {y} L{x} {y - 9} L{x + 11} {y} L{x} {y + 9}Z" fill="#c2b9a4"/>' for j, y in enumerate(range(196, 330, 13)) for x in range(160 + j % 2 * 13, 296, 26)))}{bloom(224, 142, 1.12)}{bloom(150, 230, .62)}{bloom(300, 232, .62)}{beetle}"""
save(__file__, ART)
