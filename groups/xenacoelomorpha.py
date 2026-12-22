"""Xenoturbella, the deep-sea "purple sock": a mouth, no brain, no gills, no anus."""
from _soft import *

PUR = fur("#b8609c")
P = [(60, 236, 9), (110, 226, 27), (180, 210, 38), (256, 196, 42), (326, 196, 38), (374, 208, 22)]
ART = f"""{deep("#1c2a44", "#5a7094")}{bed("#7a7488", "#5a5468")}{"".join(at(x, y, 0, '<path d="M-22 8 C-20 -10 20 -10 22 8Z" fill="#d9d3c4"/>' + line("M-12 4 L-6 -5 M0 4 V-6 M12 4 L6 -5", 2, "#a39c8a")) for x, y in ((84, 304), (380, 306), (412, 296)))}
<g transform="translate(0 58)">{shaded("body", tube(*P), *PUR, line(" ".join(f"M{x + nx * r:.0f} {y + ny * r:.0f} Q{x + ny * 7:.0f} {y - nx * 7:.0f} {x - nx * r:.0f} {y - ny * r:.0f}" for x, y, r, nx, ny in smooth(P)[6:46:5]), 3, "#97487e") + line("M242 146 C230 176 232 212 246 244", 9, "#7a3464") + line("M100 214 C180 190 280 176 380 200", 4, "#d98abc"))}
{line("M342 224 q16 12 28 0", 6, "#5f2450")}</g>{at(150, 90, 0, '<circle r="20" fill="#e0a8c9" fill-opacity=".5"/><path d="M-20 0 C-16 24 16 24 20 0" fill="none"/>' + line("M-12 18 v22 M0 20 v30 M12 18 v22", 2.6, "#e0a8c9"))}"""
save(__file__, ART)
