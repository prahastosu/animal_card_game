"""Horsetails: hollow jointed stems with whorls like bottle brushes, the last of the tree-sized Calamites."""
from _plant import *


def tail(x, top, s, c, cone=False):
    ys = list(range(int(top + 26 * s), 300, int(30 * s)))
    whorl = "" if cone else "".join(line(" ".join(f"M{x} {y} Q{x + k * f * .6:.0f} {y + 3} {x + k * f:.0f} {y - h:.0f}" for k in (1, -1) for f, h in ((g * 60, g * 34), (g * 66, g * 20), (g * 48, g * 46), (g * 26, g * 48))), 3.6 * s, c) for i, y in enumerate(ys) for g in (s * min(1, .4 + i * .14),))
    body = line(f"M{x} 320 V{top}", 14 * s, "#d9b48c" if cone else mix(c, "#ffffff", .2)) + line(" ".join(f"M{x - 6 * s:.0f} {y} H{x + 6 * s:.0f}" for y in ys), 6 * s, "#5f4a2c")
    tip = shaded(f"cone{x}", tube((x, top + 10, 11 * s), (x, top - 18, 15 * s), (x, top - 44 * s, 8 * s)), *fur("#d99a5c"), spots([(x + a * s, y, 4 * s) for i, y in enumerate(range(int(top - 46 * s), int(top + 16), 10)) for a in ((-10, 0, 10) if i % 2 else (-5, 5))], "#8a5a2c")) if cone else line(f"M{x} {top} v-14", 5 * s, c)
    return whorl + body + tip


ART = f"""{outdoors("#dcebee", "#b9d6bd", "#7faa55", "#5f7f45")}<path d="M0 262 C140 250 320 256 448 264 V300 H0Z" fill="#8fc4d0"/>{tail(60, 108, .8, "#6fae5c")}{tail(394, 92, .84, "#6fae5c")}{tail(146, 150, 1, "#5f9c45", True)}{tail(318, 172, .9, "#5f9c45", True)}{tail(228, 40, 1.2, "#4f9048")}<path d="M0 306 C120 296 320 300 448 308 V333 H0Z" fill="#5f7f45"/>"""
save(__file__, ART)
