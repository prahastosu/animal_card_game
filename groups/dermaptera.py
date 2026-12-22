"""Earwig among flower petals, pincers raised at the back."""
from _bug import *

BR = fur("#a8562c")
P = [(0, -6, 20), (0, 30, 24), (0, 66, 23), (0, 92, 17)]
half = line("M8 -92 C22 -120 40 -126 46 -160", 4, "#d99a5c") + legs([[(16, -48), (48, -72), (56, -102)], [(18, -26), (62, -28), (86, -48)], [(18, -4), (62, 22), (82, 56)]], 8, fur("#e0a860")) + shaded("pin", "M2 94 C22 92 32 112 28 134 C24 152 12 160 4 164 C12 148 14 132 10 120 C8 112 4 108 2 108Z", *fur("#7a3418"))
petal = "".join(at(224, 190, a, '<path d="M0 0 C60 -74 190 -74 262 0 C190 74 60 74 0 0Z" fill="#f7a8bc"/><path d="M30 0 H220 M50 -8 C100 -30 150 -34 200 -26 M50 8 C100 30 150 34 200 26" stroke="#e88aa4" stroke-width="4" fill="none" stroke-linecap="round"/>') for a in (18, 90, 162, 234, 306))
ART = f"""<rect width="448" height="333" fill="#8fbf6a"/>{petal}<circle cx="224" cy="190" r="34" fill="#f7cf4c"/>{at(214, 158, -52, f'''{flip(half)}{shaded("body", tube(*P), *BR, line(" ".join(f"M-30 {y} q30 10 60 0" for y in range(6, 104, 13)), 4, "#6b2f14"))}{shaded("case", "M-21 -40 H21 C24 -20 22 0 18 8 H-18 C-22 0 -24 -20 -21 -40Z", *fur("#c9803c"), line("M0 -40 V8", 3, "#8a4a1c"))}{shaded("collar", "M-18 -62 H18 C22 -52 20 -42 16 -38 H-16 C-20 -42 -22 -52 -18 -62Z", *BR)}{oval("head", 0, -78, 17, 18, fur("#8a3f1c"))}{facet(-14, -80, 5, 6, "#17110d")}{facet(14, -80, 5, 6, "#17110d")}''', 1.04)}"""
save(__file__, ART)
