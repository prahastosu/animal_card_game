"""Camel spider sprinting across the dunes behind the biggest jaws for its size."""
from _bug import *

TAN = fur("#d9a85c")
rows = [[(16, -34), (56, -64), (76, -112)], [(18, -20), (74, -26), (112, -58), (124, -76)], [(18, -6), (76, 16), (118, 22), (138, 38)], [(14, 8), (66, 62), (104, 108), (118, 140)]]
half = legs([[(16, -46), (52, -94), (60, -152)]], 15, TAN) + legs(rows, 12, TAN) + shaded("jaw", "M2 -52 C26 -58 34 -78 28 -102 C22 -122 12 -134 6 -142 C10 -124 4 -112 2 -100Z", *fur("#b8743c"), line("M8 -96 l8 4 M8 -106 l7 3 M8 -116 l6 3", 3, "#5f3416"))
P = [(0, 10, 20), (0, 50, 32), (0, 100, 28), (0, 134, 14)]
ART = f"""{floor(SANDY)}{line("M10 80 q40 -20 80 0 M20 104 q40 -20 80 0 M330 280 q40 -20 80 0 M340 304 q40 -20 80 0", 4, "#d6bc80")}{at(214, 168, 62, f'''{flip(half)}{shaded("abdomen", tube(*P), *fur("#c99a5c"), line(" ".join(f"M-40 {y} q40 10 80 0" for y in range(20, 146, 16)), 4, "#96682f"))}{oval("chest", 0, -8, 21, 20, TAN)}{oval("head", 0, -42, 28, 24, TAN)}<g fill="#17110d"><circle cx="-6" cy="-56" r="5"/><circle cx="6" cy="-56" r="5"/></g>''', 0.9)}"""
save(__file__, ART)
