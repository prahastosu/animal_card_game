"""Hydrangea, a mophead that turns blue in acid soil and pink in lime, with dogwood beside it."""
from _plant import *

BL = [("#7f9cf0", "#5f7fe0"), ("#9cb0f7", "#7a94e8"), ("#b8a8f0", "#9a86e0"), ("#8fb8f7", "#6f9ce8")]
flo = lambda x, y, r, s, c: at(x, y, r, "".join(at(0, 0, a, f'<path d="M0 0 C-22 -4 -22 -30 0 -32 C22 -30 22 -4 0 0Z" fill="{c[0]}" stroke="{c[1]}" stroke-width="2"/>') for a in (0, 90, 180, 270)) + '<circle r="4.500" fill="#fff6d0"/>', s)
pts = [(r_ * cos(i * 2.4), r_ * sin(i * 2.4)) for i in range(40, -1, -1) for r_ in (15.4 * i ** .5,)]
mop = "".join(flo(170 + a, 142 + b * .92, i * 37, .92, BL[i % 4]) for i, (a, b) in enumerate(pts))
dog = lambda x, y, s, r=0: at(x, y, r, "".join(at(0, 0, a, '<path d="M0 0 C-30 -8 -36 -44 -20 -60 C-12 -66 -4 -62 0 -54 C4 -62 12 -66 20 -60 C36 -44 30 -8 0 0Z" fill="#fff3f0" stroke="#e0a8a8" stroke-width="2.500"/><path d="M-7 -57 Q0 -46 7 -57 L0 -52Z" fill="#c9707c"/>' + line("M0 -10 V-42", 2.4, "#f0c9c4")) for a in (0, 90, 180, 270)) + '<circle r="11" fill="#a8bf5c"/>' + spots([(6 * cos(i * 1.05), 6 * sin(i * 1.05), 2.6) for i in range(6)], "#f7e88c"), s)
ART = f"""{close("#dfe9ea", "#f0f5f5")}{line("M170 200 V340", 11, "#6f8f4c")}{foliage(168, 296, -76, 150, 88, "#4f8f42", "egg", 6, 12)}{foliage(172, 300, 70, 140, 84, "#5f9c45", "egg", 6, 12)}{foliage(166, 262, -110, 130, 70, "#5f9c45", "egg", 5, 10)}<circle cx="170" cy="142" r="98" fill="#5f7fd0"/>{mop}{stalk([(460, 30), (400, 80), (370, 150), (350, 230)], 8, "#7a5a48")}{dog(372, 118, .92, 12)}{dog(350, 238, .98, 38)}{foliage(396, 84, 60, 60, 34, "#6fae4c", "egg", 3)}{foliage(364, 176, 96, 70, 38, "#6fae4c", "egg", 3)}"""
save(__file__, ART)
