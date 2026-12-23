"""Clothes moth on a jumper: the gold one does not eat, her white grubs do the damage."""
from _bug import *

GOLD = fur("#e0b45c")
knit = line(" ".join(f"M{x} {y} l12 14 l12 -14" for y in range(-6, 340, 20) for x in range(-4, 450, 28)), 7, "#b8404c")
hole = lambda x, y, s: at(x, y, 0, '<path d="M-34 4 C-38 -22 -14 -34 8 -30 C32 -28 40 -6 32 14 C22 34 -10 34 -24 26 C-32 20 -34 12 -34 4Z" fill="#4a1620"/>' + line("M-34 0 q10 6 8 16 M6 -30 q-4 10 6 16 M32 10 q-10 0 -14 -8", 5, "#d9606c"), s)
grub = lambda n, x, y, r: at(x, y, r, shaded(n, tube((-28, 0, 7), (-8, -6, 9), (14, 0, 9)), *fur("#f7efd9")) + line("M-16 -12 v16 M-4 -14 v16 M8 -10 v18", 2.4, "#d3c4a0") + '<circle cx="22" cy="2" r="7" fill="#8a5a2c"/>')
half = line("M6 -98 C22 -126 48 -138 66 -166", 4, "#a87c34") + legs([[(12, -66), (42, -84), (54, -104)], [(20, -30), (56, -34), (74, -50)]], 7, GOLD)
ART = f"""<rect width="448" height="333" fill="#c9505c"/>{knit}{hole(82, 80, 1.1)}{hole(372, 262, 1.25)}{hole(360, 70, .6)}{grub("g1", 90, 270, -20)}{grub("g2", 336, 214, 60)}
{at(218, 178, 24, f'''{flip(half)}{shaded("wings", "M-20 -62 C-44 -10 -52 60 -40 112 L-26 104 L-14 122 L0 110 L14 122 L26 104 L40 112 C52 60 44 -10 20 -62Z", *GOLD, line("M0 -60 V112 M-14 -50 C-26 0 -30 50 -26 96 M14 -50 C26 0 30 50 26 96", 3.4, "#b8883c") + shine("M-28 -20 C-36 20 -38 50 -36 76", 8, .4) + line("M-38 110 l-3 10 M-28 108 l-2 10 M-14 118 l0 9 M14 118 l0 9 M28 108 l2 10 M38 110 l3 10", 3, "#f3d48c"))}{oval("chest", 0, -62, 20, 18, GOLD)}{oval("head", 0, -86, 15, 15, fur("#d9743c"), line("M-10 -8 l-3 -7 M-4 -11 l-1 -7 M4 -11 l1 -7 M10 -8 l3 -7", 4, "#d9743c"))}{facet(-13, -86, 4.500, 5, "#17110d")}{facet(13, -86, 4.500, 5, "#17110d")}''', .96)}"""
save(__file__, ART)
