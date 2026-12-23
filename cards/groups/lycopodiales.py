"""Clubmoss creeping over the forest floor, holding up pale clubs whose dust once lit theatre flashes."""
from _plant import *

fuzz_ = lambda pts, size, c, w=12: stalk(pts, w, c) + sprig(pts, lambda x, y, r, t: foliage(x, y, r, size, 5, c, "lance", 0), 1, 1, lean=38)
club = lambda x, y, h: line(f"M{x} {y} V{y - h}", 5, "#a8b85c") + shaded(f"k{x}", tube((x, y - h + 6, 7), (x, y - h - 26, 10), (x, y - h - 64, 7)), *fur("#e8d07c"), line(" ".join(f"M{x - 12} {yy} l12 7 l12 -7" for yy in range(int(y - h - 62), int(y - h + 8), 11)), 3, "#b8983c"))
ART = f"""{outdoors("#dfe9e0", "#b8cdb0", "#8a6a48", "#6f5038")}{line("M50 -10 V260 M396 -10 V262", 38, "#c3cfc0")}
{fuzz_([(-10, 300), (90, 286), (200, 300), (320, 284), (460, 298)], 17, "#4f8a3c")}{fuzz_([(80, 288), (74, 240), (90, 196)], 20, "#5f9c45")}{fuzz_([(360, 288), (372, 236), (358, 190)], 20, "#5f9c45")}{club(168, 186, 60)}{club(224, 186, 66)}{club(284, 194, 62)}{line("M194 214 C176 206 168 196 168 180 M196 216 C214 208 224 200 224 180 M250 216 C274 210 284 200 284 188", 5, "#a8b85c")}{fuzz_([(180, 296), (190, 250), (196, 210)], 20, "#6fae4c")}{fuzz_([(270, 294), (262, 250), (250, 212)], 20, "#6fae4c")}<g fill="#f0dc8c">{"".join(f'<circle cx="{x}" cy="{y}" r="3"/>' for x, y in ((250, 70), (262, 54), (246, 90), (310, 86), (324, 70), (312, 108)))}</g>"""
save(__file__, ART)
