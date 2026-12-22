"""Tomatoes, a chilli and an aubergine, delicious cousins of deadly nightshade."""
from _plant import *

cal = lambda x, y, s, c="#5f9c45": at(x, y, 0, "".join(foliage(0, 0, r, 30, 10, c, "lance", 0) for r in (-110, -70, -24, 24, 70, 110)) + line("M0 0 V-24", 7, c), s)
tom = lambda n, x, y, r, c="#e0382c": ball(n, x, y, r, fur(c), r * .9) + cal(x, y - r * .82, r / 46)
aub = at(322, 196, 14, shaded("aub", "M0 -92 C26 -88 30 -50 44 -14 C64 30 46 92 0 94 C-46 92 -64 30 -44 -14 C-30 -50 -26 -88 0 -92Z", *fur("#5a2f78"), shine("M-32 30 C-34 4 -24 -20 -16 -40", 10, .4)) + '<path d="M-28 -72 L-20 -100 C-10 -108 10 -108 20 -100 L28 -72 L14 -80 L6 -62 L-4 -80 L-16 -64Z" fill="#6f9c45"/>' + line("M0 -100 C0 -116 6 -122 12 -128", 10, "#6f9c45"))
chil = at(396, 250, 0, shaded("chil", tube((0, -56, 15), (6, -10, 14), (-6, 36, 9), (-30, 66, 2)), *fur("#e0402c"), shine("M-6 -40 C-4 -20 -2 0 -6 20", 4, .5)) + '<path d="M-17 -54 C-14 -72 14 -72 17 -54 C8 -48 -8 -48 -17 -54Z" fill="#5f9c45"/>' + line("M0 -66 C0 -80 6 -86 4 -96", 6, "#5f9c45"))
star = lambda x, y, s: at(x, y, 0, petals(0, 0, 5, 34, 9, "#f7dc3c", 0, "point", edge="#d9ac1c") + '<path d="M-5 0 L0 -13 L5 0 L0 7Z" fill="#e8942c"/>', s)
cut_ = at(222, 270, 0, '<ellipse rx="50" ry="44" fill="#d9302c"/><ellipse rx="43" ry="37" fill="#f08070"/>' + "".join(at(0, 0, a, '<path d="M0 -8 C-16 -12 -16 -30 0 -32 C16 -30 16 -12 0 -8Z" fill="#d9402c"/>' + spots([(-4, -18, 2.4), (5, -22, 2.4), (0, -27, 2.4)], "#f7e6a0")) for a in range(0, 360, 72)))
ART = f"""{close("#dfead0", "#eff5e6")}{line("M-10 20 C60 40 140 30 220 60 C260 74 290 40 330 60", 9, "#6f9c45")}{line("M96 40 V80 M176 48 C190 70 200 80 200 96", 6, "#6f9c45")}{foliage(40, 26, 160, 90, 44, "#4f8f42", "egg", 4, 6)}{foliage(236, 64, 150, 84, 42, "#4f8f42", "egg", 4, 6)}{foliage(150, 40, 20, 60, 30, "#5f9c45", "egg", 3, 5)}{star(276, 58, .9)}{star(56, 100, .8)}{aub}{chil}{tom("t1", 104, 132, 54)}{tom("t2", 204, 138, 46, "#f0702c")}{tom("t3", 98, 252, 60)}{cut_}"""
save(__file__, ART)
