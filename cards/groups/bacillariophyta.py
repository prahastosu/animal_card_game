"""Diatoms: algae in glass boxes, engraved like jewellery."""
from _germ import *


def wheel(x, y, s, c):
    w = mix(c, "#2a1a0a", .4)
    pores = "".join(f'<circle cx="{q * cos(radians(a)):.1f}" cy="{q * sin(radians(a)):.1f}" r="{r}" fill="#fffbe6"/>' for q, n, r in ((70, 28, 4), (54, 20, 4.4), (38, 14, 4.4), (22, 8, 4.4)) for a in (360 * i / n for i in range(n)))
    return at(x, y, 0, f'<circle r="86" fill="{w}"/><circle r="80" fill="{c}"/>{pores}<circle r="9" fill="{w}"/>', s)


def boat(x, y, r, s, c):
    w = mix(c, "#2a1a0a", .4)
    return at(x, y, r, f'<path d="M0 -96 C34 -60 34 60 0 96 C-34 60 -34 -60 0 -96Z" fill="{c}" stroke="{w}" stroke-width="6"/>' + line(" ".join(f"M{k * 5} {b} L{k * 21 * (1 - (b / 100) ** 2):.0f} {b + 2}" for b in range(-72, 76, 12) for k in (1, -1)), 3.4, "#fffbe6") + line("M0 -80 V80", 4, w) + f'<circle r="7" fill="{w}"/>', s)


tri = lambda x, y, r, s, c: at(x, y, r, f'<path d="M0 -62 C16 -20 30 4 58 32 C20 26 -20 26 -58 32 C-30 4 -16 -20 0 -62Z" fill="{c}" stroke="{mix(c, "#2a1a0a", .4)}" stroke-width="6" stroke-linejoin="round"/>' + spots([(0, 4, 7), (0, -20, 4), (0, -38, 3), (20, 14, 4), (-20, 14, 4), (38, 23, 3), (-38, 23, 3)], "#fffbe6"), s)
chain = "".join(at(300 + i * 33, 290 - i * 7, -12, '<rect x="-15" y="-24" width="30" height="48" rx="5" fill="#b8c45c" stroke="#5f6f24" stroke-width="4"/><circle r="7" fill="#7f963c"/>') for i in range(5))
star = "".join(at(360, 206, a, '<rect x="-4" y="-46" width="8" height="42" rx="4" fill="#e0b05c" stroke="#7a5424" stroke-width="2.500"/>') for a in range(0, 360, 45))
ART = f"""{deep("#1f5a6a", "#cfeef0")}{wheel(148, 136, 1.18, "#d9a04c")}{boat(306, 104, 28, .98, "#a8b84c")}{boat(60, 276, -62, .56, "#d9b05c")}{tri(402, 70, 14, .78, "#e0905c")}{star}{chain}{tri(196, 288, -12, .66, "#a8b84c")}"""
save(__file__, ART)
