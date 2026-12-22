"""Garden tiger moth flashing its orange underwings: taste me and regret it."""
from _bug import *

FORE = "M10 -52 C50 -96 110 -118 158 -114 C172 -104 166 -76 152 -56 C130 -22 80 -8 16 -8Z"
HIND = "M12 -20 C50 -30 100 -22 122 2 C130 34 108 74 72 88 C40 80 18 40 8 14Z"
half = f'''{shaded("hind", HIND, *fur("#f07a2c"), '<g fill="#26345c" stroke="#1a1420" stroke-width="3"><ellipse cx="52" cy="6" rx="11" ry="10"/><ellipse cx="96" cy="16" rx="12" ry="11"/><ellipse cx="74" cy="50" rx="13" ry="12"/><ellipse cx="42" cy="44" rx="8" ry="8"/></g>')}{shaded("fore", FORE, *fur("#5f3a26"), line("M30 -80 C44 -56 40 -36 56 -4 M70 -108 C66 -76 84 -52 78 -8 M112 -120 C106 -90 126 -70 116 -26 M40 -54 C60 -64 70 -56 80 -48 M80 -76 C96 -80 104 -72 118 -72 M118 -84 C132 -84 144 -92 164 -92 M82 -36 C96 -42 108 -36 124 -42", 9, "#fbf3e3"))}{line("M8 -74 C24 -94 40 -100 60 -106", 5, "#f3e3cc")}'''
P = [(0, -48, 21), (0, -12, 20), (0, 30, 18), (0, 70, 8)]
ART = f"""{big_leaf("#7fae5c", "#6a984a")}{at(224, 184, -14, f'''{flip(half)}{shaded("body", tube((0, 0, 19), (0, 36, 18), (0, 78, 8)), *fur("#f07a2c"), line("M-14 14 h28 M-14 30 h28 M-12 46 h24 M-8 60 h16", 7, "#1a1420"))}{shaded("chest", "M-26 -40 C-24 -66 -12 -74 0 -74 C12 -74 24 -66 26 -40 C24 -10 12 6 0 6 C-12 6 -24 -10 -26 -40Z", *fur("#5f3a26"), line("M-22 -58 q22 12 44 0", 6, "#e0402c"))}{oval("head", 0, -76, 14, 11, fur("#5f3a26"))}{facet(-12, -78, 5, 5, "#17110d")}{facet(12, -78, 5, 5, "#17110d")}''', 1.06)}"""
save(__file__, ART)
