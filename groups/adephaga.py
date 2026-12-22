"""Green tiger beetle, so fast on its feet that it outruns its own eyesight."""
from _bug import *

GRN = fur("#2fae5c")
COP = ("", "#c9703c", "#8a4420")
half = line("M12 -96 C32 -116 48 -122 60 -150", 5, "#8a4420") + legs([[(20, -48), (62, -76), (76, -122)], [(28, -22), (78, -28), (118, -60)], [(28, 0), (76, 44), (94, 104)]], 9, COP) + shaded("jaw", "M2 -108 C16 -110 24 -122 20 -142 C16 -150 8 -152 2 -150 C10 -140 10 -126 0 -120Z", *fur("#7a4420"))
ART = f"""{floor(SANDY)}{line("M20 262 h60 M4 284 h50 M44 306 h40 M10 236 h36", 5, "#d6bc80")}{at(224, 180, 48, f'''{flip(half)}{shaded("case", "M-38 -34 C-46 20 -42 70 0 98 C42 70 46 20 38 -34 C20 -42 -20 -42 -38 -34Z", *GRN, line("M0 -40 V98", 3.4, "#14663a") + '<g fill="#f7f0d0"><ellipse cx="-28" cy="-8" rx="7" ry="6"/><ellipse cx="28" cy="-8" rx="7" ry="6"/><ellipse cx="-31" cy="22" rx="7" ry="6"/><ellipse cx="31" cy="22" rx="7" ry="6"/><ellipse cx="-14" cy="28" rx="6" ry="6"/><ellipse cx="14" cy="28" rx="6" ry="6"/><ellipse cx="-24" cy="56" rx="7" ry="6"/><ellipse cx="24" cy="56" rx="7" ry="6"/><ellipse cx="-10" cy="78" rx="5" ry="5"/><ellipse cx="10" cy="78" rx="5" ry="5"/></g>' + shine("M-20 -24 C-24 -4 -22 12 -20 20", 6, .35))}
{shaded("collar", "M-24 -70 H24 C28 -58 28 -46 22 -36 H-22 C-28 -46 -28 -58 -24 -70Z", *GRN)}{shaded("head", "M-22 -72 C-30 -90 -22 -112 0 -114 C22 -112 30 -90 22 -72Z", *GRN)}{facet(-24, -94, 11, 13, "#4a2a1c")}{facet(24, -94, 11, 13, "#4a2a1c")}''', .98)}"""
save(__file__, ART)
