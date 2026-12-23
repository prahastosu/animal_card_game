"""Coffee: ripe cherries clustered at every joint, one opened on its pair of beans."""
from _plant import *

TW = [(30, -10), (120, 70), (220, 130), (330, 210), (420, 340)]
ch = lambda n, x, y, r, c: ball(n, x, y, r, fur(c)) + f'<circle cx="{x + r * .2:.0f}" cy="{y + r * .62:.0f}" r="{r * .2:.1f}" fill="{mix(c, "#2a0a0a", .5)}"/>'
cl = "".join(ch(f"c{i}{j}", x + dx, y + dy, 19, c) for i, (x, y) in enumerate(((120, 72), (222, 134), (326, 214))) for j, (dx, dy, c) in enumerate(((-24, 8, "#d92c2c"), (-8, 28, "#e0402c"), (18, 24, "#c9242c"), (28, -2, "#e8a02c"), (4, -14, "#d92c2c"), (-16, -22, "#8fae3c"))))
bean = lambda x, y, r, s: at(x, y, r, '<ellipse rx="26" ry="18" fill="#6a4228"/><ellipse cx="-3" cy="-4" rx="20" ry="11" fill="#855638"/>' + line("M-22 2 C-8 -8 6 10 22 -2", 4, "#3a2214"), s)
opened = at(112, 236, 0, '<circle r="46" fill="#c9242c"/><circle r="38" fill="#f7c9b8"/><path d="M-3 -30 C-34 -28 -34 28 -3 30Z" fill="#f3e6b8"/><path d="M3 -30 C34 -28 34 28 3 30Z" fill="#e3d29a"/>')
fl = lambda x, y, s: at(x, y, 0, petals(0, 0, 5, 30, 8, "#ffffff", 0, "point", edge="#cfd6c8") + '<circle r="5" fill="#f0e0a0"/>', s)
ART = f"""{close("#e8dccb", "#f5eee3")}{foliage(120, 70, -58, 130, 56, "#3f7a3c", "oval", 6)}{foliage(124, 66, 34, 140, 58, "#4f8f42", "oval", 6)}{foliage(222, 134, 40, 150, 62, "#5f9c45", "oval", 6)}{foliage(218, 138, 222, 130, 56, "#3f7a3c", "oval", 6)}{foliage(328, 208, 52, 130, 56, "#4f8f42", "oval", 6)}{foliage(324, 216, 214, 130, 56, "#5f9c45", "oval", 6)}{stalk(TW, 9, "#7a6a48")}{cl}{fl(170, 101, .95)}{fl(272, 168, 1.05)}{fl(376, 268, .95)}{opened}{bean(48, 300, -16, 1)}{bean(176, 304, 24, 1)}{bean(112, 312, 4, .9)}"""
save(__file__, ART)
