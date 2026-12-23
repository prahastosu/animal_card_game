"""Ribbon worm, metres of it in loose loops, harpooning a bristle worm with its sticky snout."""
from _soft import *

INKY = ("#a87a9c", "#5f3a5a", "#3a2038")
P = [(-20, 96, 12), (60, 60, 13), (150, 92, 13), (128, 176, 13), (52, 186, 13), (40, 110, 13), (130, 40, 13), (222, 90, 13), (204, 210, 13), (100, 262, 13), (60, 306, 13), (150, 316, 13), (256, 270, 14), (300, 190, 15), (292, 128, 16)]
s = smooth(P)
cut = lambda w, c, a, off=0: f'<path d="M{" L".join(f"{x + nx * off:.1f} {y + ny * off:.1f}" for x, y, _, nx, ny in s[a:a + 6])}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"/>'
# short overlapping pieces, so the worm passes over itself where it crosses
worm = "".join(cut(28, INKY[2], a) + cut(21, INKY[1], a) + cut(3, "#e6cfe0", a, 5) + cut(3, "#e6cfe0", a, -5) for a in range(0, len(s) - 3, 3))
ART = f"""{floor(SANDY)}{worm}
{line("M294 114 C306 84 330 92 336 70 C342 50 366 60 376 76 M336 70 l6 -24 M348 60 l22 -16 M364 64 l26 -6 M376 76 l14 20", 6, "#fff3f7")}{at(394, 86, 78, shaded("prey", tube((-60, 8, 5), (-30, -4, 10), (0, 4, 11), (30, -2, 9)), *fur("#e0785c"), line("M-44 -20 v40 M-30 -20 v40 M-16 -20 v40 M-2 -20 v40 M12 -20 v40", 3, "#a8442c")) + line(" ".join(f"M{x} -10 l-3 -9 M{x} 12 l-3 9" for x in range(-46, 30, 12)), 3, "#e0785c"))}
{oval("head", 293, 122, 19, 24, INKY)}<g fill="#17110d"><circle cx="284" cy="112" r="2.600"/><circle cx="302" cy="112" r="2.600"/></g>"""
save(__file__, ART)
