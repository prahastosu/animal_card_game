"""Red mangrove on stilts at the turn of the tide, spear-shaped seedlings dropping ready to root."""
from _plant import *
from _feather import swell

roots = "".join(line(f"M224 {y} C{224 + k * w * .5:.0f} {y - 6} {224 + k * w:.0f} {y + 30} {224 + k * (w + 10):.0f} 330", 11 - i, c) for i, (y, w, c) in enumerate(((150, 40, "#8a5a40"), (142, 74, "#96644a"), (134, 108, "#8a5a40"), (128, 142, "#96644a"))) for k in (1, -1))
clump = lambda x, y, s: "".join(foliage(x + dx * s, y + dy * s, r, 50 * s, 25 * s, c, "oval", 0) for dx, dy, r, c in ((-20, 10, -80, "#3f7a3c"), (20, 10, 80, "#3f7a3c"), (-14, 0, -44, "#4f8f42"), (14, 0, 44, "#4f8f42"), (0, 0, 0, "#5f9c45"), (-6, 14, -110, "#5f9c45"), (6, 14, 110, "#5f9c45"), (0, 12, -20, "#6fae4c"), (0, 12, 24, "#6fae4c")))
seed = lambda x, y, h=46: line(f"M{x} {y} V{y + 8}", 7, "#8a5a40") + f'<path d="M{x - 5} {y + 8} C{x - 8} {y + h * .6:.0f} {x - 5} {y + h * .9:.0f} {x} {y + h + 10} C{x + 5} {y + h * .9:.0f} {x + 8} {y + h * .6:.0f} {x + 5} {y + 8}Z" fill="#7fae4c"/>'
ART = f"""<rect width="448" height="333" fill="#d3ecf0"/>{swell(238, "#7fc6cf")}{line("M224 142 V40 M224 110 L140 60 M224 100 L310 56 M224 130 L84 104 M224 126 L364 100", 13, "#8a5a40")}{roots}{"".join(seed(x, y) for x, y in ((110, 120), (166, 86), (290, 84), (338, 118), (224, 74)))}{"".join(clump(x, y, s) for x, y, s in ((64, 100, 1), (384, 96, 1), (120, 66, 1.05), (330, 60, 1.05), (180, 42, 1.05), (268, 40, 1.05), (224, 26, 1.05)))}{swell(270, "#6fb8c4", .9)}{fish("f1", 226, 304, 4, .8, fur("#f7c93c"))}{fish("f2", 160, 314, 0, .6, fur("#f7c93c"))}{seed(414, 244, 50)}"""
save(__file__, ART)
