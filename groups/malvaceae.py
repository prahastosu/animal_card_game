"""Cacao pods growing straight from the trunk, one cracked open on its sweet white pulp."""
from _plant import *

pod = lambda n, x, y, r, s, c: at(x, y, r, line("M0 -86 V-104", 9, "#7a5a40") + shaded(n, "M0 -90 C30 -80 46 -40 44 0 C42 44 18 78 0 98 C-18 78 -42 44 -44 0 C-46 -40 -30 -80 0 -90Z", *fur(c), line("M0 -88 V94 M-3 -86 C-28 -50 -30 30 -8 82 M3 -86 C28 -50 30 30 8 82", 5, mix(c, "#3a140a", .35))), s)
half = at(330, 226, 66, '<path d="M0 -104 C36 -92 54 -44 52 0 C50 50 22 90 0 112 C-22 90 -50 50 -52 0 C-54 -44 -36 -92 0 -104Z" fill="#c9742c"/><path d="M0 -90 C28 -80 42 -40 40 0 C38 42 18 76 0 94 C-18 76 -38 42 -40 0 C-42 -40 -28 -80 0 -90Z" fill="#f7e3b8"/>' + "".join(oval(f"b{i}{k}", k * 15, -56 + i * 26, 14, 14.5, ("#ffffff", "#f3ece6", "#cfc0c4")) for i in range(5) for k in (1, -1)) + "".join(f'<ellipse cx="{k * 15}" cy="{-56 + i * 26}" rx="6" ry="8" fill="#a87a8f" fill-opacity=".5"/>' for i in range(5) for k in (1, -1)))
bean = lambda x, y, r: at(x, y, r, '<ellipse rx="16" ry="10" fill="#6a3a22"/>' + line("M-9 -1 q9 -5 18 0", 2.6, "#96603c"))
bl = lambda x, y, s: at(x, y, 0, petals(0, 0, 5, 24, 8, "#fff3e6", 0, "point", edge="#d9a8a0") + '<circle r="6" fill="#d9486a"/>', s)
T = [(150, 340, 54), (146, 220, 44), (150, 100, 40), (144, -10, 44)]
ART = f"""{close("#cfe3c6", "#e3efdc")}{foliage(150, 30, 112, 190, 72, "#4f8f42", "oval", 6)}{foliage(150, 20, 76, 200, 72, "#5f9c45", "oval", 6)}{shaded("trunk", tube(*T), *fur("#8a6a50"), spots([(130, 180, 9), (160, 250, 11), (128, 290, 7), (156, 60, 8)], "#a8886c"))}{foliage(130, 20, -112, 160, 60, "#4f8f42", "oval", 5)}{pod("p1", 206, 140, -26, .96, "#e0862c")}{pod("p2", 88, 206, 22, 1, "#c9402c")}{pod("p3", 176, 268, -14, .72, "#8fae3c")}{bl(150, 116, 1)}{bl(168, 94, .8)}{bl(120, 90, .8)}{half}{bean(260, 306, 10)}{bean(296, 316, -16)}{bean(330, 304, 30)}"""
save(__file__, ART)
