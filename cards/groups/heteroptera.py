"""Striped shield bug in warning red and black: bite it and it stinks."""
from _bug import *

RED = fur("#e0402c")
K = "#241a1c"
BL = ("#5f5258", K, "#120c0e")
half = line("M12 -112 L38 -138 L54 -176", 5, K) + legs([[(40, -62), (82, -88), (96, -122)], [(56, -20), (104, -28), (128, -54)], [(52, 30), (98, 66), (112, 104)]], 11, BL)
ART = f"""{big_leaf()}{at(224, 176, 26, f'''{flip(half)}{oval("rim", 0, 18, 72, 80, fur("#f0a03c"), line(" ".join(f"M{70 * cos(radians(a)):.0f} {78 * sin(radians(a)):.0f} L{54 * cos(radians(a)):.0f} {60 * sin(radians(a)):.0f}" for a in range(-20, 210, 25)), 11, K))}
{shaded("shield", "M-62 -34 C-64 30 -44 78 0 90 C44 78 64 30 62 -34Z", *RED, line("M0 -40 V92 M-22 -40 C-24 10 -20 50 -8 86 M22 -40 C24 10 20 50 8 86 M-46 -40 C-48 6 -42 40 -26 72 M46 -40 C48 6 42 40 26 72", 10, K) + shine("M-54 -20 C-56 10 -50 30 -40 48", 5, .35))}
{shaded("collar", "M-30 -84 H30 C48 -74 66 -58 68 -38 C40 -24 -40 -24 -68 -38 C-66 -58 -48 -74 -30 -84Z", *RED, line("M0 -86 V-26 M-20 -86 L-26 -26 M20 -86 L26 -26 M-38 -78 L-50 -32 M38 -78 L50 -32", 9, K))}{shaded("head", "M-22 -82 C-22 -100 -12 -118 0 -118 C12 -118 22 -100 22 -82Z", *RED, line("M-8 -120 V-80 M8 -120 V-80", 7, K))}{facet(-21, -88, 6, 6, "#120c0e")}{facet(21, -88, 6, 6, "#120c0e")}''', .98)}"""
save(__file__, ART)
